# Social images

shoalmark's profile banners, safe-zone overlays, link preview and version-free repository card, built in the locked D62b three-beat claim palette (dark `#0D1720` with `#D9E4EC` / `#F1E1B0`; light `#F8F4E3` with `#10202E` / `#795611`). Flat grounds throughout; no gradients, shadows, decorative lines, or pink underlines.

| Files | Size | Use |
|---|---|---|
| `header-brand.svg`, `header-brand-1500x500.png` | 1500 × 500 (3 : 1) | shoalmark's X profile header (dark D62b) |
| `header-founder.svg`, `header-founder-1500x500.png` | 1500 × 500 (3 : 1) | personal X profile header (light D62b; no name and no handle) |
| `cover.svg`, `cover-1584x396.png` | 1584 × 396 (4 : 1) | personal LinkedIn profile cover (light D62b) |
| `cover-brand.svg`, `cover-brand-1128x191.png`, `cover-brand-2256x382.png` | 1128 × 191 (1×), 2256 × 382 (2×) | shoalmark's LinkedIn company page banner (dark D62b) |
| `safe-zones/*.png` | matching each banner | each banner with its profile-picture and crop exclusion zones overlaid for checking |
| `link-preview-1200x630.png` | 1200 × 630 | the site's Open Graph link preview |
| `repository-card-1200x630.png` | 1200 × 630 | version-free GitHub repository social preview |

## Sources and type

- **Outlined SVGs.** Each banner SVG (`header-brand.svg`, `header-founder.svg`, `cover.svg`, `cover-brand.svg`) converts all text to outlined `<path>` elements so no viewer falls back to another font. Each companion PNG is rasterized directly from its SVG.
- **Fonts.** Opening sentences are set in Inter 600 (`../fonts/sans.ttf`, tracking `-0.03 em`, size B `0.875` of closing). Closing sentences are set in Adobe's official unmodified **Source Serif 4 Variable** `4.005R` TrueType pair (`../fonts/SourceSerif4Variable-Roman.ttf`, `../fonts/SourceSerif4Variable-Italic.ttf`; web surfaces use the matching unmodified TrueType WOFF2 pair `../fonts/SourceSerif4Variable-Roman.ttf.woff2` and `../fonts/SourceSerif4Variable-Italic.ttf.woff2`), at `wght` 475, `opsz` 24 fixed, tracking `-0.015 em`, with only *together.* (including its full stop) in true italic. Quiet labels and URLs use IBM Plex Mono (`../fonts/mono-400.woff2`, `../fonts/mono-600.woff2`).
- **Link preview and repository card.** `link-preview-1200x630.png` is copied byte for byte from the canonical D62b site share card (`og-card-2.png`, SHA-256 `2f075355dfbb08b8a502b11254dcf871fc76de9ff180789d70ae05ed94017ae7`). `repository-card-1200x630.png` carries the same version-free D62b share card (`hail · the open protocol for people and agents`) with no release number.
- **The Pricke.** Drawn on its 16-unit pixel grid at whole-multiple scales with crisp edges.

## Safe zones

Every word and mark stands clear of platform profile pictures and edge crops. Inspect `safe-zones/*.png` and preview in each platform's own uploader before publishing:

- **X headers (`1500 × 500`):** profile picture circle centred at `(205, 470)` with radius `215 px`; all content stays inside the vertical crop band `y = 60..440`.
- **Personal LinkedIn cover (`1584 × 396`):** profile picture circle centred at `(260, 380)` with radius `225 px`; all content stays inside the horizontal crop band `x = 90..1494`.
- **Shoalmark LinkedIn company banner (`1128 × 191` / `2256 × 382`):** lower-left company logo exclusion rectangle `x = 0..180, y = 95..191` at 1× (`x = 0..360, y = 190..382` at 2×); all content stays inside the outer trim band `x = 40..1088, y = 20..171` at 1× (`x = 80..2176, y = 40..342` at 2×). The Pricke and wordmark sit beside the two-line claim, clear of the lower-left company logo.

## Alt text

- `header-brand`: shoalmark's X profile header on a dark ground (#0D1720): the green pixel Pricke and wordmark shoalmark at the top left; at the right, "hail · the open protocol for people and agents", followed by "Give agents the work. Keep the decision." in light ink and "Enjoy what you accomplish together." in warm sand serif with "together." italic; "shoalmark.tools" at the bottom right.
- `header-founder`: Personal X profile header on warm paper (#F8F4E3) with no name or handle: the green pixel Pricke and wordmark shoalmark at the top left; at the right, "hail · shoalmark.tools", followed by "Give agents the work. Keep the decision." in dark ink and "Enjoy what you accomplish together." in warm bronze serif with "together." italic; below, "Every hand-off leaves a record of who asked, what was checked, and who decides."
- `cover`: Personal LinkedIn profile cover on warm paper (#F8F4E3): the green pixel Pricke and wordmark shoalmark at the top left; at the right, "hail · the open protocol for people and agents", followed by "Give agents the work. Keep the decision." and "Enjoy what you accomplish together." with "together." italic; "shoalmark.tools" at the bottom right.
- `cover-brand`: shoalmark's LinkedIn company page banner on a dark ground (#0D1720): the green pixel Pricke and wordmark shoalmark beside two lines of the claim, "Give agents the work. Keep the decision." and "Enjoy what you accomplish together." with "together." italic, kept clear of the lower-left company logo; "shoalmark.tools" at the bottom right.
- `link-preview`, `repository-card`: shoalmark's share card on a dark ground (#0D1720): the green pixel Pricke and wordmark shoalmark at the top left; the four-line claim "Give agents the work. / Keep the decision. / Enjoy what you / accomplish together." with "together." italic; "hail · the open protocol for people and agents" at the bottom left and "shoalmark.tools" at the bottom right.
