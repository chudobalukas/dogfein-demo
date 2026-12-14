# dogfein-demo

Verejná ukážka vernostnej appky kaviarne Dogfein pre majiteľku. Beží na GitHub Pages
na adrese https://dogfein.elarioncreative.eu.

## Spustenie
- `python3 -I src/build.py` zostaví z `src/demo.html` súbor `index.html` v koreni (verejná ukážka s manifestom
  a ikonami) a `dist/dev.html` (pracovné demo pre artifact, nie je v gite).
- Zmenu zdroja v `src/` treba zostaviť a commitnúť aj `index.html` – GitHub Pages ho servíruje z koreňa.
- `index.html`, `manifest.webmanifest`, ikony `icon-*.png`, `CNAME` a `.nojekyll` ostávajú v koreni (GitHub Pages,
  relatívne cesty).

## Odkazy
- Zdroj ukážky: [src/demo.html](../src/demo.html), zostavenie: [src/build.py](../src/build.py)
