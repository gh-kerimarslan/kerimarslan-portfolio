# Kerim Arslan

**Creating, curating, capturing.**

English-first portfolio development for kerimarslan.com.tr.

## Current preview / R15

The main navigation follows the artist's original hierarchy: **STUDIO / FIELD / PRACTICE / ABOUT**. FIELD opens by default. The masthead logo, slogan and footer identity return to FIELD at the top, including when FIELD is already open. The original 7 STUDIO, 12 FIELD and 4 ART projects retain their existing titles and sequence. Girişimcilik Vakfı and Mix Festival also appear in FIELD. Dyson and Grundig remain in the archive data but are omitted from the current collection and next-project sequence.

Photography and film remain media within these contexts. They do not replace the original categories.

Covers run edge to edge in a responsive 16:8 frame with a centred crop. Project photographs also run edge to edge and retain their source proportions. Decorative dividers and link underlines have been removed; text retains readable side margins and keyboard focus remains visible. Six low-resolution cover selections were corrected using larger source images or full project frames; see `docs/image-quality-r03.md`. The red navigation accent is exploratory.

Only Patek Philippe uses a four-second composited light loop: 16:8 on desktop and an individually framed 4:5 mobile version. The other six Studio projects use their original static cover photographs and previous framing. Only visible covers load and play; off-screen/hidden collections and background tabs pause. Reduced-motion users see static photographs; data-saving and blocked-autoplay modes expose an explicit Play control. Each cover has a pause control. FIELD and PRACTICE photographs and project galleries are unchanged. Source URLs, output dimensions and effect settings are recorded in `content/studio-motion.json`, with a deterministic renderer in `scripts/render_studio_motion.py`.

The header stays visible while scrolling. The spacious white masthead follows the artist’s supplied reference: navigation on the left, the uppercase Creating, curating, capturing. signature centred, and existing Behance, Instagram and Vimeo profiles on the right beside the original red K mark. Category names navigate directly to their collection; adjacent chevrons open project disclosures. Active categories remain red, bold and underlined. Mobile uses two centred rows; social profiles and the full artist signature remain available in the footer. The original Art grouping is presented as Practice; old art links remain supported. About opens its own view with a source-based biography, selected milestones and two Apaçık Radyo archive links. The same mark also appears in the contact footer. Centred three- or four-line captions frame the collection with the brand or work title, context when documented, medium and published year. Project counts and the introductory location label have been removed. The homepage introduction is compact. The expanded biography and milestones start with the artist’s photography club and peer exhibition in 2008. Solo and curatorial exhibition titles are directly visible with roles. Browser back navigation preserves the preceding same-site page, selected collection and scroll position. Visible Back controls have been removed; collection menus and the project footer remain available. The uploaded transparent mark is used without a background in both the site and favicon. The final Nelumbo Studios / IM Production panels and contact footer are preserved from R01.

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

Client, product, agency and service credits supplied by the artist are now explicit in the collection captions and individual project pages. Unprovided client relationships are not inferred. The biography and remaining archival text are still review drafts.

Preview pages carry `noindex`; robots.txt disallows crawling.

## Rights

Photography, films, artworks and written material remain the property of their respective rights holders. No reuse rights are granted. The current CSS requests native Helvetica and disables synthesized weights. No Helvetica font binaries are bundled. Identical rendering across devices, including thin and medium cuts, requires the appropriate webfont files. Instrument Sans remains in the archive assets under the SIL Open Font License but is no longer loaded; see `assets/fonts/OFL.txt`.
