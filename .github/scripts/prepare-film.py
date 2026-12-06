"""Include the film in the static site only when its source is present."""
from pathlib import Path
import subprocess

root = Path("website")
video = root / "banglabolo-film.mp4"
page = root / "index.html"
marker = "<!-- BANG LABOLO FILM -->"
html = page.read_text(encoding="utf-8")
if not video.is_file():
    print("Film not uploaded; preserving the site without a video player.")
    raise SystemExit(0)
poster = root / "film-poster.jpg"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", "17.8", "-i", str(video), "-frames:v", "1", "-vf", "scale=1280:-2", "-q:v", "3", str(poster)], check=True)
if not poster.is_file() or marker not in html:
    raise RuntimeError("Film poster or insertion point missing")
section = """<section class="section film" id="film" data-od-id="film">
<div class="film-layout">
<div class="film-copy"><h2>Keep the meaning. Find the voice.</h2>
<p>A short film about BanglaBolo, from the first draft to natural Bangladeshi Bengali.</p>
<div class="film-meta"><i aria-hidden="true"></i><span>19 seconds · 1080p · 60 fps</span></div>
<p class="film-disclaimer">The comparisons and score graphics in the film are illustrative, not measured benchmark results.</p></div>
<div class="film-player"><video controls playsinline preload="none" width="1920" height="1080" poster="film-poster.jpg" aria-label="BanglaBolo short film"><source src="banglabolo-film.mp4" type="video/mp4">Your browser does not support video. <a href="banglabolo-film.mp4">Open the film</a>.</video></div>
</div></section>"""
page.write_text(html.replace(marker, section, 1), encoding="utf-8")
print("Film section and poster ready.")
