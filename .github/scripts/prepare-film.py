"""Build a browser-friendly film from the shared repository montage."""
from pathlib import Path
import json
import shutil
import statistics
import subprocess

root = Path("website")
assets = Path("assets")
public = root / "assets"
public.mkdir(exist_ok=True)
shutil.copyfile(assets / "logo.svg", public / "logo.svg")
gif = assets / "banglabolo.gif"
original = next((p for p in (assets / "banglabolo-noir.mp4", assets / "banglabolo-film.mp4") if p.is_file()), assets / "banglabolo-noir.mp4")
if not gif.is_file():
    print("Shared logo ready; no montage found.")
    raise SystemExit(0)
if gif.stat().st_size < 10000 or gif.read_bytes()[:6] not in (b"GIF87a", b"GIF89a"):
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
    # Motion compensation improves temporal cadence, but cannot restore the original frames or soundtrack.
    ffmpeg("-ignore_loop", "1", "-i", source, "-t", f"{duration:.3f}", "-vf",
           "fps=15,tpad=stop_mode=clone:stop_duration=0.2,minterpolate=fps=30:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=fdiff:scd_threshold=8",
           "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "10", "-pix_fmt", "yuv420p", "-movflags", "+faststart", film)
ffmpeg("-i", film, "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "12", "-deadline", "good", "-cpu-used", "4", "-row-mt", "1", "-c:a", "libopus", "-b:a", "160k", webm)
meta = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(film)]))
video_info = next(s for s in meta["streams"] if s["codec_type"] == "video")
width, height = video_info["width"], video_info["height"]
has_audio = any(s["codec_type"] == "audio" for s in meta["streams"])
print(f"Published media: {width}x{height} at {video_info['avg_frame_rate']}; audio: {has_audio}")
if original.is_file():
    original_meta = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(original)]))
    input_video = next(s for s in original_meta["streams"] if s["codec_type"] == "video")
    for key in ("codec_name", "width", "height", "avg_frame_rate"):
        assert video_info[key] == input_video[key], f"Source video changed: {key}"
ffmpeg("-ss", min(17.8, duration - 0.1), "-i", film, "-frames:v", "1", "-q:v", "2", poster)
# Sample edge colors offline. No live canvas, blur filter or video pixel readback in the browser.
raw = subprocess.check_output(["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", str(film), "-vf", "fps=4,scale=8:4:flags=area", "-pix_fmt", "rgb24", "-f", "rawvideo", "-"])
frames = []
def rgb(pixels):
    return "#" + "".join(f"{int(statistics.median(p[c] for p in pixels)):02x}" for c in range(3))
for i in range(0, len(raw) - 95, 96):
    p = [raw[j:j+3] for j in range(i, i+96, 3)]
    frames.append([rgb([p[y*8] for y in range(4)]), rgb([p[y*8+7] for y in range(4)]), rgb([p[x] for x in range(8)] + [p[24+x] for x in range(8)])])
if not frames or not poster.is_file():
    raise RuntimeError("Montage assets missing")
page = root / "index.html"
html = page.read_text(encoding="utf-8")
hero = '<section class="hero" data-od-id="hero" data-enter>'
point = '<div class="demo" data-od-id="terminal">'
if hero not in html or point not in html:
    raise RuntimeError("Hero or terminal missing")
montage = """<figure class="montage" id="showcase"><div class="film-matte" id="film-matte"><div class="montage-screen">
<video id="montage-video" controls controlslist="nodownload noremoteplayback" disablepictureinpicture playsinline muted preload="metadata" poster="assets/montage-poster.jpg" width="__FILM_WIDTH__" height="__FILM_HEIGHT__" data-has-audio="__FILM_AUDIO__" aria-label="BanglaBolo short film"><source src="assets/montage.mp4" type="video/mp4"><source src="assets/montage.webm" type="video/webm">Your browser does not support video playback.</video></div></div>
<div class="film-toolbar" id="film-toolbar" hidden>
<button type="button" id="film-play" aria-label="Play film"><svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path id="film-icon" d="M8 5v14l11-7z"/></svg><span>Play</span></button>
<label class="sr-only" for="film-progress">Film position</label><input id="film-progress" type="range" min="0" max="1000" step="1" value="0" aria-label="Film position">
<span id="film-time" class="film-time">0:00 / 0:19</span>
<button type="button" id="film-audio" aria-label="Unmute film" hidden><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M4 9h4l5-4v14l-5-4H4zM17 9l5 6m0-6-5 6" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><span>Sound off</span></button>
<button type="button" id="film-full" aria-label="Full screen"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M9 4H4v5m11-5h5v5M4 15v5h5m11-5v5h-5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg><span>Full screen</span></button>
</div><p class="film-status" id="film-status" role="status" hidden></p>
<script type="application/json" id="film-colors">""" + json.dumps(frames, separators=(",", ":")) + """</script></figure></section>
<section class="terminal-feature" id="examples" data-od-id="examples"><h2>Try the examples</h2>"""
html = html.replace(hero, hero.replace('class="hero"', 'class="hero has-montage"') + '<div class="ambient-field" aria-hidden="true"><div class="ambient-plane is-active"></div><div class="ambient-plane"></div><div class="ambient-veil"></div></div>', 1)
html = html.replace('<div class="hero-heading">', '<div class="hero-heading"><div class="glyph-field" aria-hidden="true"><span lang="bn-BD">কথা</span><span lang="bn-BD">ভাষা</span><span lang="bn-BD">ভঙ্গি</span></div>', 1)
montage = montage.replace("__FILM_WIDTH__", str(width)).replace("__FILM_HEIGHT__", str(height)).replace("__FILM_AUDIO__", str(has_audio).lower())
html = html.replace(point, montage + "\n" + point, 1)

page.write_text(html, encoding="utf-8")
print(f"Film ready: {film.stat().st_size:,} bytes; {duration:.2f}s; {len(frames)} matte samples. Original MP4: {original.is_file()}.")
