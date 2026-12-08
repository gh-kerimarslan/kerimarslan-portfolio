# Kerim Arslan — R16

The independent portfolio now preserves the **current public kerimarslan.com.tr site**, captured on 8 December 2026: its thin typography, 160px masthead, Studio / Field / Art / About navigation, six social icons, 4% margins, 16:9 covers, hover titles, About cards and project-page content. The original Adobe font kit loads unmodified; no font binaries are redistributed. The existing Patek Philippe cover animation remains the only moving cover, respecting reduced motion and pausing offscreen. Source images remain on the artist's Adobe CDN.

`development` is the GitHub Pages review preview. `main` and the existing custom-domain Adobe site are separate. R16 does not change domain routing.

## Office

`office.html`, also linked as **Office** in the footer, is a working first version of the artist's valley-facing office. The architectural image is an AI-generated scene prepared for this site. It is an image-backed interactive environment, not a navigable 3D model.

- Daily tracking: dated tasks, priority, completion, editing, filters and notes by day.
- Preliminary accounting: income / expense entries, dates, paid / pending state, separate received, paid, receivable and payable totals. Integer cents avoid rounding drift in totals. This is a tracking ledger, without invoicing, tax calculations or bank connections.
- Business development: opportunities, contact, stage, next step and follow-up date.
- Focus timer, uncluttered landscape view, JSON backup / import and undo after removing entries.

Office records use `localStorage` on the visitor's current browser and origin. The empty UI is public; user-entered records never enter the repository or a server. There is no authentication, account system, server-side data storage or cross-device sync. JSON import validates records and merges by ID. Users are told how data storage and backups work. No financial or project data is preloaded.

The copied Contact form opens an email draft; it does not imply a backend message was sent. Image viewing, mobile navigation, keyboard controls and source film embeds work independently of Adobe's application JS.

## Preview

No framework build is needed. Serve the repository as static files. For the managed preview daemon, run `python3 scripts/prepare_preview.py` first; this copies public source to ignored `dist/`. `.openai/hosting.json` is checkout-local preview configuration.

`content/live-snapshot.json` records source pages. `scripts/mirror_live.py` can refresh the 32-page snapshot (requires beautifulsoup4). Review source-site changes before refreshing. The older JSON collection and build scripts are retained as an archive; **do not run `build_index.py` on this snapshot**, since it generates the previous design.

## Validation

JavaScript syntax and all local page links checked. Browser checks covered the live-style masthead, project image rendering, mobile menu, office layout, task persistence after reload, task completion, financial totals and status, editing, opportunity creation and scene-only mode. QA entries were removed. Browser-local storage is separate on preview and future production origins; export/import when moving.
