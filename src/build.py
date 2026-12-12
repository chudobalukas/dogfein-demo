"""Zostaví ukážku Dogfein appky zo src/demo.html.

Výstupy:
- index.html v koreni repa – verejná ukážka pre majiteľku (GitHub Pages), s manifestom a ikonami,
- dist/dev.html – pracovné demo pre artifact na claude.ai (v .gitignore).

Spustenie: python3 -I src/build.py
"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "src"

HEAD_PUBLIC = """<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-180.png">
<meta name="theme-color" content="#2b2b2b">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Dogfein">
<meta name="apple-mobile-web-app-status-bar-style" content="black">
<meta name="description" content="Ukážka vernostnej appky kaviarne Dogfein.">"""


def data_uri(name: str) -> str:
    raw = (SRC / "img" / name).read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(raw).decode()


def build(owner: bool, head: str) -> str:
    s = (SRC / "demo.html").read_text(encoding="utf-8")
    s = s.replace("%%LOGO_TEXT%%", data_uri("dogfein-text.svg"))
    s = s.replace("%%LOGO_FULL%%", data_uri("dogfein-logo.svg"))
    s = s.replace("%%OWNER%%", "true" if owner else "false")
    s = s.replace("%%HEAD%%", head)
    if owner:
        s = s.replace("<title>Dogfein – demo vernostnej appky</title>",
                      "<title>Dogfein – ukážka vernostnej appky</title>")
    assert "%%" not in s, "nenahradená značka v demo.html"
    return s


(ROOT / "index.html").write_text(build(True, HEAD_PUBLIC), encoding="utf-8")
(ROOT / "dist").mkdir(exist_ok=True)
(ROOT / "dist" / "dev.html").write_text(build(False, ""), encoding="utf-8")
print("index.html a dist/dev.html zostavené")
