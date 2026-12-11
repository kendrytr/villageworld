# The Learning Village — v0.1.0
A fictional late-18th-century Virginia-inspired village for kindergarten supplemental learning. First playable vertical slice; not a finished commercial game or full curriculum.

## Run locally
Unzip, open a terminal in the extracted project folder, run `python -m http.server 8000`, and open `http://localhost:8000`. No package install, server API, account or secret key is necessary. The modules require HTTP(S). A separate standalone HTML preview is also supplied; browser behavior when opening local files varies, and PWA installation/service workers require HTTP(S) on localhost or HTTPS.

## Publish on GitHub Pages
1. Create a repository, e.g. `learning-village`.
2. Upload the contents of this directory (not an enclosing folder). Keep index.html, src/, assets/, style.css, sw.js and manifest.webmanifest at repository root.
3. Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save.
4. Open the published site URL displayed by GitHub. On a supported browser, choose Install app or Add to Home Screen. The offline cache requires a successful initial online load. Do not upload children's real personal information.
5. For subsequent releases, preserve the local storage key and migrate schema if required. Update the cache version and file list in sw.js.

## Play
Create a nickname. Skip or read the four-part introduction. Select Guided adventure for the four activities or explore the panoramic village by dragging and using the arrow controls. Tap apples to add them, or drag them to the basket. Tap a picture and choose its letter, or drag it to the letter. Plant a seed, water it, provide light and observe a time-compressed model. Turn the pages of an original story and answer a question. The guided adventure concludes at the afternoon gathering. Grown-ups contains profiles, progress, preferences, and testing tools.

## Architecture
- `src/main.js`: scene, interaction, camera, lesson UI, storybook and parent interface.
- `src/data.js`: stable lesson objectives, scene anchors, story and narration data.
- `src/state.js`: versioned local save state, profiles, activity records.
- `src/audio.js`: temporary browser narration and original synthesized melody.
- `assets/`: original procedural SVG environments and standalone props; PNG app icons.
- `docs/`: art direction, planned scope, limitations, roadmap, QA.
- `tests/`: automated data/state checks and browser smoke test intended for local execution.

No external tracking, purchases, paid voice services, or imported reference images. Browser speech may be unavailable or use an operating-system network voice; choose offline/system voices if needed. No claim of mastery or complete SOL coverage. See docs/QA.md.
