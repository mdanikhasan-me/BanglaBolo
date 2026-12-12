"""Build a browser-friendly film from the shared repository montage."""
from pathlib import Path
import json
import shutil
import hashlib
import subprocess

root = Path("website")
assets = Path("assets")
public = root / "assets"
public.mkdir(exist_ok=True)
shutil.copyfile(assets / "logo.svg", public / "logo.svg")
gif = assets / "banglabolo.gif"
original = next((p for p in (assets / "banglabolo-noir.mp4", assets / "banglabolo-film.mp4") if p.is_file()), assets / "banglabolo-noir.mp4")
if not gif.is_file() and not original.is_file():
    print("Shared logo ready; no montage found.")
    raise SystemExit(0)
if not original.is_file() and (gif.stat().st_size < 10000 or gif.read_bytes()[:6] not in (b"GIF87a", b"GIF89a")):
    raise RuntimeError("Invalid montage")
source = original if original.is_file() else gif
film = public / "montage.mp4"
poster = public / "montage-poster.jpg"
webm = public / "montage.webm"
def ffmpeg(*args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *map(str, args)], check=True)
duration = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", str(source)]))
if original.is_file():
    # Fast-start remux only. Preserve the exact video and audio streams.
    ffmpeg("-i", original, "-map", "0:v:0", "-map", "0:a?", "-c", "copy", "-movflags", "+faststart", film)
else:
    # Duplicate frames for compatible cadence; do not synthesize distorted text or pretend this is the 60fps master.
    ffmpeg("-ignore_loop", "1", "-i", source, "-t", f"{duration:.3f}", "-vf",
           "fps=30",
           "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "10", "-pix_fmt", "yuv420p", "-movflags", "+faststart", film)
# The original MP4 is the primary source. Produce a compatibility fallback
# without delaying the entire deployment with a slow archival VP9 encode.
ffmpeg("-i", film, "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "18", "-deadline", "realtime", "-cpu-used", "8", "-row-mt", "1", "-c:a", "libopus", "-b:a", "160k", webm)
meta = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(film)]))
video_info = next(s for s in meta["streams"] if s["codec_type"] == "video")
width, height = video_info["width"], video_info["height"]
# Content-addressed names prevent stale CDN byte ranges from mixing builds.
film_name = "montage-" + hashlib.sha256(film.read_bytes()).hexdigest()[:12] + ".mp4"
webm_name = "montage-" + hashlib.sha256(webm.read_bytes()).hexdigest()[:12] + ".webm"
has_audio = any(s["codec_type"] == "audio" for s in meta["streams"])
print(f"Published media: {width}x{height} at {video_info['avg_frame_rate']}; audio: {has_audio}")
if original.is_file():
    original_meta = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(original)]))
    input_video = next(s for s in original_meta["streams"] if s["codec_type"] == "video")
    for key in ("codec_name", "width", "height", "avg_frame_rate"):
        assert video_info[key] == input_video[key], f"Source video changed: {key}"
    def stream_hash(path):
        return subprocess.check_output(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(path), "-map", "0:v:0", "-map", "0:a?", "-c", "copy", "-f", "streamhash", "-hash", "sha256", "-"])
    assert stream_hash(original) == stream_hash(film), "Original encoded streams changed"
    print("Original video and audio stream SHA-256 hashes match the primary published MP4.")
ffmpeg("-ss", min(17.8, duration - 0.1), "-i", film, "-frames:v", "1", "-q:v", "2", poster)
# Offline ambient envelope: sample full-frame illumination, not just the edges.
# A weighted temporal window prevents white flashes and abrupt dark cuts from
# repeatedly extinguishing the surrounding light. No browser pixel readback.
raw = subprocess.check_output(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(film), "-vf", "fps=4,scale=16:9:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
samples = []
stride = 16 * 9 * 3
for offset in range(0, len(raw) - stride + 1, stride):
    pixels = [raw[j:j+3] for j in range(offset, offset+stride, 3)]
    luma = [(.2126*r + .7152*g + .0722*b)/255 for r,g,b in pixels]
    bright = sum(v**1.5 for v in luma)/len(luma)
    red = sum(max(0, r - max(g,b))/255 for r,g,b in pixels)/len(pixels)
    warmth = sum(max(0,r-b)/255 for r,g,b in pixels)/len(pixels)
    samples.append([bright,red,warmth])
frames = []
weights = [1, 2, 3, 4, 5, 4, 3, 2, 1]
for i in range(len(samples)):
    envelope = [sum(w*samples[max(0,min(len(samples)-1,i+j-4))][c] for j,w in enumerate(weights))/sum(weights) for c in range(3)]
    light, red, warm = envelope
    # Keep a persistent warm red bed during darker frames; ivory light is
    # intentionally bounded so the headline remains legible.
    target = [min(.32,.17+red*.60+light*.02),min(.12,.035+light*.085),min(.15,.05+warm*.28)]
    if frames:
        target = [max(prev-.022,min(prev+.022,value)) for prev,value in zip(frames[-1],target)]
    frames.append([round(v,4) for v in target])
assert all(.03 <= v <= .32 for frame in frames for v in frame)
assert all(abs(a-b)<=.023 for x,y in zip(frames,frames[1:]) for a,b in zip(x,y))
if not frames or not poster.is_file():
    raise RuntimeError("Montage assets missing")
page = root / "index.html"
html = page.read_text(encoding="utf-8")
hero = '<section class="hero" data-od-id="hero" data-enter>'
point = '<div class="demo" data-od-id="terminal">'
if hero not in html or point not in html:
    raise RuntimeError("Hero or terminal missing")
montage = """<figure class="montage" id="showcase"><div class="film-matte" id="film-matte"><div class="montage-screen">
<video id="montage-video" controls controlslist="nodownload noremoteplayback" disablepictureinpicture playsinline muted preload="none" poster="assets/montage-poster.jpg" width="__FILM_WIDTH__" height="__FILM_HEIGHT__" data-has-audio="__FILM_AUDIO__" data-source-fps="__FILM_FPS__" data-source-master="__FILM_MASTER__" aria-label="BanglaBolo short film"><source src="assets/montage.mp4" type="video/mp4"><source src="assets/montage.webm" type="video/webm">Your browser does not support video playback.</video></div></div>
<div class="film-toolbar" id="film-toolbar" hidden>
<button type="button" id="film-play" aria-label="Play film"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path id="film-icon" d="M8 5v14l11-7z"/></svg><span>Play</span></button>
<label class="sr-only" for="film-progress">Film position</label><input id="film-progress" type="range" min="0" max="1000" step="1" value="0" aria-label="Film position">
<span id="film-time" class="film-time">0:00 / 0:19</span>
<button type="button" id="film-audio" aria-label="Unmute film" hidden><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4zM17 9l5 6m0-6-5 6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Sound off</span></button>
<button type="button" id="film-light" aria-label="Turn ambient light off" aria-pressed="true"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.6"/><path d="M12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg><span>Light</span></button><button type="button" id="film-full" aria-label="Full screen"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M9 4H4v5m11-5h5v5M4 15v5h5m11-5v5h-5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span>Full screen</span></button>
</div><p class="film-status" id="film-status" role="status" hidden></p>
<script type="application/json" id="film-colors">""" + json.dumps(frames, separators=(",", ":")) + """</script></figure></section>
<section class="terminal-feature" id="examples" data-od-id="examples"><h2>Try the examples</h2>"""
html = html.replace(hero, hero.replace('class="hero"', 'class="hero has-montage"') + '<div class="ambient-field" aria-hidden="true"><div class="ambient-bed"></div><div class="ambient-red"></div><div class="ambient-white"></div><div class="ambient-warm"></div><div class="ambient-veil"></div></div><div class="glyph-field" aria-hidden="true"><span lang="bn-BD" style="--x:9%;--y:3%;--size:clamp(46px,6vw,115px);--alpha:.09;--tilt:-13deg;--yaw:-17deg;--duration:23s;--delay:-4s;--tone:#bca4a8">কথা</span><span lang="bn-BD" class="outline" style="--x:39%;--y:7%;--size:clamp(42px,5vw,96px);--alpha:.08;--tilt:9deg;--yaw:24deg;--duration:27s;--delay:-10s;--tone:#eadcdb">ভাষা</span><span lang="bn-BD" class="outline" style="--x:5%;--y:76%;--size:clamp(56px,8vw,150px);--alpha:.065;--tilt:-8deg;--yaw:-25deg;--duration:29s;--delay:-7s;--tone:#d6a3aa">ভঙ্গি</span><span lang="bn-BD" style="--x:31%;--y:82%;--size:clamp(40px,5vw,96px);--alpha:.11;--tilt:18deg;--yaw:12deg;--duration:21s;--delay:-11s;--tone:#e65c77">অ</span><span lang="bn-BD" class="outline" style="--x:82%;--y:1%;--size:clamp(40px,6vw,106px);--alpha:.075;--tilt:12deg;--yaw:-18deg;--duration:26s;--delay:-8s;--tone:#c9afb4">বলতে</span><span lang="bn-BD" style="--x:77%;--y:82%;--size:clamp(42px,6vw,120px);--alpha:.075;--tilt:-12deg;--yaw:20deg;--duration:24s;--delay:-5s;--tone:#d6a3aa">শব্দ</span><span lang="bn-BD" style="--x:95%;--y:48%;--size:clamp(36px,5vw,85px);--alpha:.075;--tilt:8deg;--yaw:-20deg;--duration:28s;--delay:-9s;--tone:#e65c77">ম</span></div>', 1)

montage = montage.replace("__FILM_WIDTH__", str(width)).replace("__FILM_HEIGHT__", str(height)).replace("__FILM_AUDIO__", str(has_audio).lower()).replace("__FILM_FPS__", video_info["avg_frame_rate"]).replace("__FILM_MASTER__", str(original.is_file()).lower())
html = html.replace(point, montage + "\n" + point, 1)

html = html.replace("assets/montage.mp4", "assets/" + film_name).replace("assets/montage.webm", "assets/" + webm_name)
film.rename(public / film_name)
webm.rename(public / webm_name)
film = public / film_name
html = html.replace("</head>", '<link rel="preload" as="image" href="assets/montage-poster.jpg" fetchpriority="high"></head>', 1)
page.write_text(html, encoding="utf-8")
# Exact published skill and references stay synchronized with their source.
for rel in ("SKILL.md", "references/natural-bangla.md", "references/chat-expressions.md", "references/region-usage.md","references/contextual-decisions.md"):
    dest = root / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(rel, dest)
watch = root / "watch" / "index.html"
if watch.is_file():
    base = "https://mdanikhasan-me.github.io/BanglaBolo/"
    video_schema = {"@context":"https://schema.org","@type":"VideoObject","@id":base+"watch/#video","name":"BanglaBolo introduction","description":"Short film introducing the BanglaBolo Bengali writing skill and example rewrites.","thumbnailUrl":[base+"assets/montage-poster.jpg"],"uploadDate":"2026-12-06","duration":"PT19.2S","contentUrl":base+"assets/"+film_name,"inLanguage":"en"}
    watch_html = watch.read_text(encoding="utf-8").replace("__WATCH_MP4__", film_name).replace("__WATCH_WEBM__", webm_name)
    watch_html = watch_html.replace("</head>", '<script type="application/ld+json">'+json.dumps(video_schema)+'</script></head>', 1)
    watch.write_text(watch_html, encoding="utf-8")
print(f"Film ready: {film.stat().st_size:,} bytes; {duration:.2f}s; {len(frames)} matte samples. Original MP4: {original.is_file()}.")
