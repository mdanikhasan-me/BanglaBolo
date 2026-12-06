"""Stage the shared repository assets for GitHub Pages."""
from pathlib import Path
import shutil
import subprocess

root = Path("website")
assets = Path("assets")
public = root / "assets"
public.mkdir(exist_ok=True)
shutil.copyfile(assets / "logo.svg", public / "logo.svg")
gif = assets / "banglabolo.gif"
if not gif.is_file():
    print("Shared logo ready; montage not present in the repository.")
    raise SystemExit(0)

if gif.stat().st_size < 10000 or gif.read_bytes()[:6] not in (b"GIF87a", b"GIF89a"):
    raise RuntimeError("Expected the full GIF montage, not a placeholder.")
shutil.copyfile(gif, public / gif.name)
poster = public / "montage-poster.jpg"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", "3", "-i", str(gif), "-frames:v", "1", "-q:v", "3", str(poster)], check=True)
if not poster.is_file():
    raise RuntimeError("Montage poster missing")

page = root / "index.html"
html = page.read_text(encoding="utf-8")
hero = '<section class="hero" data-od-id="hero" data-enter>'
point = '<div class="demo" data-od-id="terminal">'
if hero not in html or point not in html:
    raise RuntimeError("Hero or terminal missing")
montage = """<figure class="montage" id="showcase"><div class="montage-screen">
<img id="montage-image" src="assets/montage-poster.jpg" data-poster="assets/montage-poster.jpg" data-animation="assets/banglabolo.gif" width="768" height="432" alt="BanglaBolo montage: Keep the meaning. Fix the voice." fetchpriority="high">
<button type="button" id="montage-toggle" aria-pressed="false"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7 4l14 8L7 20z"/></svg><span>Play animation</span></button>
<noscript><a href="assets/banglabolo.gif">Open the animation</a></noscript></div>
<figcaption>A short film about BanglaBolo. The score graphics illustrate the concept; they are not measured results.</figcaption></figure></section>
<section class="terminal-feature" id="examples" data-od-id="examples"><h2>Try the examples</h2>"""
html = html.replace(hero, hero.replace('class="hero"', 'class="hero has-montage"'), 1)
html = html.replace(point, montage + "\n" + point, 1)
page.write_text(html, encoding="utf-8")
print("Shared GIF and poster staged; montage is now the hero.")
