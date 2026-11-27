# Kerim Arslan

**Creating, Curating, Capturing.**

Art, photography and film portfolio. Initial development scaffold for kerimarslan.com.tr.

## Development

The `development` branch contains the working draft. `main` is reserved for reviewed releases.

No installation or build step is required. From the repository directory:

```sh
python3 -m http.server 8000
```

Open http://localhost:8000. The draft contains three equal sections and one film player that loads only on request.

## Files

- `index.html`, `assets/styles.css`, `assets/site.js`: first structure and interactions.
- `assets/*.webp`: optimized derivatives of the artist's published photographs.
- `content/archive-inventory.json`: 32 public pages from the existing portfolio, with image and film source references. This is a source inventory, not a final project selection.
- `content/asset-sources.json`: provenance for the draft images.
- `docs/content-checklist.md`: materials and editorial decisions needed for the new site.

The draft currently carries `noindex`. Domain configuration and GitHub Pages deployment are not enabled by this scaffold. Production launch requires a final content selection, confirmed credits, language review, removal of draft indexing restrictions, and domain configuration.

All photography, films, artworks and written material remain the property of their respective rights holders. No permission to reuse these materials is granted by this repository.
