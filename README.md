# Kerim Arslan

**Creating, Curating, Capturing.**

An English-first portfolio across art, photography and film. First visual preview for kerimarslan.com.tr.

## Preview contents

- An image-led homepage grounded in 18 years of photographic experience.
- A statement based on the artist's view that a photograph is a way of saying: **this exists**.
- A curated initial selection of 16 projects, with equal navigation for art, photography and film.
- Category filters, individual project pages, accessible photograph viewing and on-demand Vimeo playback.
- About, Nelumbo Studios, IM Production / Being Present, and contact sections.

The selection and copy are a first editorial proposal. Exact project credits and final texts require artist review. No direct client relationship is inferred from a pictured brand or product.

## Local development

No dependency installation or framework build is required:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000. From the repository root, regenerate the homepage project cards after editing the collection:

```sh
python3 scripts/build_index.py
```

## Structure

- `index.html`: homepage with a static, accessible project list.
- `project.html`: individual project shell, populated from the collection.
- `assets/styles.css`, `assets/site.js`, `assets/project.js`: responsive design and interactions.
- `content/projects.json`: the initial curated selection, descriptions and source references.
- `content/asset-sources.json`: image provenance for local optimized cover images.
- `content/archive-inventory.json`: source inventory of 32 pages from the previous portfolio.
- `docs/content-checklist.md`: editorial and production checklist.

Cover images and the Instrument Sans font are served locally. Interior project galleries currently reference the artist's original Adobe Portfolio CDN; the corresponding downloaded web assets are preserved separately. Before leaving Adobe, localize the approved gallery selection and confirm all film links. The archive's full-resolution masters and video sources are not stored in Git.

`development` contains the review preview; `main` is reserved for reviewed releases. The custom domain is configured separately when the site is ready. Preview pages carry `noindex` and the robots file disallows crawling.

## Rights

Photography, films, artworks and written material remain the property of their respective rights holders. This repository grants no reuse rights to these materials. Instrument Sans is distributed under the SIL Open Font License; see `assets/fonts/OFL.txt`.
