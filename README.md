# Kerim Arslan

**Creating, Curating, Capturing.**

English-first portfolio development for kerimarslan.com.tr.

## Current preview / R05

The main navigation follows the artist's original hierarchy: **STUDIO / FIELD / ART / ABOUT**. FIELD opens by default. The original 7 STUDIO, 12 FIELD and 4 ART projects retain their existing titles and sequence. Four additional IM Production films appear in FIELD.

Photography and film remain media within these contexts. They do not replace the original categories.

Covers run edge to edge in a responsive 16:8 frame with a centred crop. Project photographs also run edge to edge and retain their source proportions. Decorative dividers and link underlines have been removed; text retains readable side margins and keyboard focus remains visible. Six low-resolution cover selections were corrected using larger source images or full project frames; see `docs/image-quality-r03.md`. The red navigation accent is exploratory.

The header stays visible while scrolling. Centred three- or four-line captions frame the collection with the brand or work title, context when documented, medium and published year. Project counts and the introductory location label have been removed. The homepage introduction is compact. The two-sentence biography reflects listening and accompanying people in how they and their work wish to be seen. The final Nelumbo Studios / IM Production panels and contact footer are preserved from R01.

## Development

`development` contains the review preview. `main` is reserved for reviewed releases. The preview is published through GitHub Pages from the root of `development`; the personal custom domain is configured separately when the site is ready.

No installation or framework build is required:

```sh
python3 -m http.server 8000
```

After editing `content/projects.json`, regenerate the homepage project list:

```sh
python3 scripts/build_index.py
```

## Content

- `content/site-structure.json`: original navigation, default section and source project sequence.
- `content/projects.json`: project selection, titles, source references, galleries and film IDs.
- `content/archive-inventory.json`: 32 source pages from the old portfolio.
- `content/asset-sources.json`: provenance for locally prepared cover derivatives.
- `docs/preview-r02.md`: latest editorial direction.

The restored original covers and interior galleries currently reference the artist's Adobe Portfolio CDN. Downloaded web assets are preserved separately. Localize the final approved selection before ending the Adobe service. The full-resolution photo masters and source videos are not stored in Git.

Detailed personal credits, the two-sentence biography and final project text remain subject to artist review. No direct client relationship is inferred from a pictured brand or product.

Preview pages carry `noindex`; robots.txt disallows crawling.

## Rights

Photography, films, artworks and written material remain the property of their respective rights holders. No reuse rights are granted. Instrument Sans is distributed under the SIL Open Font License; see `assets/fonts/OFL.txt`.
