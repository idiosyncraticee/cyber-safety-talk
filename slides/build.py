#!/usr/bin/env python3
"""Build slides/deck.html from slides/src/.

Edit the slide files in slides/src/slides/ and the shared styles in
slides/src/deck.css, then run:

    python3 slides/build.py

The result is one self-contained HTML file you can open in any browser
and present full screen. No installs needed; this uses only Python's
standard library.

License: MIT (see LICENSE). The slide content is CC BY 4.0.
"""
from pathlib import Path
import html
import re

HERE = Path(__file__).resolve().parent
SRC = HERE / "src"

# Slide order. Each name is a file in src/slides/ without ".html".
ORDER = [
    "cover", "email", "updates", "passwords", "codes",
    "phonelock", "hangup", "fakes", "links", "tricked",
]

FONT = ("https://fonts.googleapis.com/css2?family=Atkinson+Hyperlegible"
        ":wght@400;700&display=swap")

VIEWER_CSS = """
html, body { margin: 0; height: 100%; background: #111; overflow: hidden; }
#stage { position: absolute; left: 50%; top: 50%; width: 1920px; height: 1080px;
         transform-origin: center center; }
#stage > section { position: absolute; inset: 0; width: 1920px; height: 1080px;
                   box-sizing: border-box; display: none; }
#stage > section.on { display: flex; }
section > aside { display: none; }
.slide-num { position: absolute; right: 64px; bottom: 48px; margin: 0;
             font-size: 32px; font-weight: 700; opacity: .75; }
#notes { position: fixed; left: 0; right: 0; bottom: 0; max-height: 40vh; overflow: auto;
         background: #fff; color: #111; font: 18px/1.5 Verdana, sans-serif;
         padding: 16px 24px; white-space: pre-wrap; display: none; z-index: 10; }
#notes.on { display: block; }
#help { position: fixed; left: 12px; bottom: 8px; color: #888; font: 13px Verdana, sans-serif; }
@media print {
  @page { size: 1920px 1080px; margin: 0; }
  html, body { overflow: visible; height: auto; background: none; }
  #stage { position: static; transform: none !important; width: auto; height: auto; }
  #stage > section { position: relative; display: flex !important; page-break-after: always; }
  #notes, #help { display: none !important; }
}
"""

VIEWER_JS = """
(function () {
  var slides = Array.prototype.slice.call(document.querySelectorAll('#stage > section'));
  var notes = document.getElementById('notes');
  var i = Math.max(0, Math.min(slides.length - 1, (parseInt(location.hash.slice(1), 10) || 1) - 1));
  function fit() {
    var s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    document.getElementById('stage').style.transform = 'translate(-50%, -50%) scale(' + s + ')';
  }
  function show(n) {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach(function (el, k) { el.classList.toggle('on', k === i); });
    var a = slides[i].querySelector('aside');
    notes.textContent = 'Slide ' + (i + 1) + ' notes\\n\\n' + (a ? a.textContent.trim() : '');
    history.replaceState(null, '', '#' + (i + 1));
  }
  document.addEventListener('keydown', function (e) {
    if (['ArrowRight', 'PageDown', ' ', 'Enter'].indexOf(e.key) >= 0) { show(i + 1); e.preventDefault(); }
    else if (['ArrowLeft', 'PageUp', 'Backspace'].indexOf(e.key) >= 0) { show(i - 1); e.preventDefault(); }
    else if (e.key === 'Home') show(0);
    else if (e.key === 'End') show(slides.length - 1);
    else if (e.key === 'n' || e.key === 'N') notes.classList.toggle('on');
    else if (e.key === 'f' || e.key === 'F') { if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen(); }
  });
  document.getElementById('stage').addEventListener('click', function () { show(i + 1); });
  window.addEventListener('resize', fit);
  fit(); show(i);
})();
"""


def main() -> None:
    css = (SRC / "deck.css").read_text(encoding="utf-8")
    parts = []
    for n, name in enumerate(ORDER, start=1):
        text = (SRC / "slides" / f"{name}.html").read_text(encoding="utf-8").strip()
        if not re.match(r'<section id="%s"' % re.escape(name), text):
            raise SystemExit(f"{name}.html must start with <section id=\"{name}\" ...>")
        number = f'<p class="slide-num">{n}</p>\n'
        text = text.replace("<aside>", number + "<aside>", 1) if "<aside>" in text \
            else text.replace("</section>", number + "</section>")
        parts.append(text)
    page = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape("Staying safe from scams")}</title>
<link rel="stylesheet" href="{FONT}">
<style>
{css}
{VIEWER_CSS}
</style>
</head>
<body>
<!-- Built by slides/build.py from slides/src/. Edit those files, not this one. -->
<div id="stage">
{chr(10).join(parts)}
</div>
<div id="notes"></div>
<div id="help">Right arrow or click: next. Left arrow: back. N: speaker notes. F: full screen.</div>
<script>{VIEWER_JS}</script>
</body>
</html>
"""
    out = HERE / "deck.html"
    out.write_text(page, encoding="utf-8")
    print(f"Wrote {out} ({len(ORDER)} slides)")


if __name__ == "__main__":
    main()
