# Social images

shoalmark's images for profiles and link previews, in Direction B. The headers and the cover are Forma's kit; the link
preview and the repository card are Visual 5, the site's share card.

| Files | Size | Use |
|---|---|---|
| `header-brand.svg`, `header-brand-1500x500.png` | 1500 × 500 (3 : 1) | the brand's profile header |
| `header-founder.svg`, `header-founder-1500x500.png` | 1500 × 500 (3 : 1) | a founder's profile header: no name and no handle in it |
| `cover.svg`, `cover-1584x396.png` | 1584 × 396 (4 : 1) | a person's profile cover on a professional network |
| `safe-zones/*.png` | the same | each header with the zones it keeps clear drawn over it, for checking |
| `link-preview-1200x630.png` | 1200 × 630 | the site's link preview |
| `repository-card-1200x630.png` | 1200 × 630 | a repository's social preview |

- **Sources.** Each header's SVG is its source; the PNG beside it is its export, drawn by a browser engine from that
  SVG. The link preview and the repository card are the same picture, Visual 5; its source is a page of site round 3c
  (`visuals/visual-5-share-card.html` with the site's stylesheet), which stays in the shoalmark org repository.
- **Safe zones.** The profile picture sits over each header's lower left; every word and mark stands clear of it (the
  dashed circle in `safe-zones/`: on the 3 : 1 headers, centre 205, 470, radius 215; on the 4 : 1 cover, centre 260,
  380, radius 225) and inside the band a network keeps when it crops (3 : 1: 60 to 440 px from the top; 4 : 1: 90 to
  1494 px from the left). These are the kit's reading of the networks' layouts: look at each in the network's own
  preview before it goes up.
- **The words** are the site's: *Give agents the work. Keep the decision.*, with the pink line under the decision;
  hail, *the open protocol for people and agents*; and shoalmark.tools. The founder's header adds the film's title and
  its hour, *The night shift*, *23:14*; the cover adds the site's line *Every hand-off leaves a record of who asked,
  what was checked, and who decides.* The headers and the cover carry no release number; the share card names the
  release, hail v0.2.0.
- **Type.** The headers' SVGs name their two open fonts by path, `../fonts/sans.ttf` (Inter) and
  `../fonts/mono-400.woff2`, `mono-600.woff2` (IBM Plex Mono), with their licences beside them in `fonts/` at this
  repository's root; open an SVG from this folder for its type to show. The PNGs need no font.
- **The Pricke** stands in them as `mark/` draws it, in pixels.
- **These are copies.** The headers, the cover and their safe zones match, byte for byte, Forma's kit filed in the
  shoalmark org repository at commit `f7f242a4`, in `go-to-market/p2bg9r/site-r3/track-a/site-r3/brand/social/`;
  the link preview and the repository card match `site3c-visual-5-share-card-1200x630.png` at commit `fb0c6fc6`, in
  `go-to-market/p2bg9r/site-r3c/track-a/site-r3c/visuals/`. Check a copy against its source by its sha256.

## Alt text

- `header-brand`: shoalmark's profile header: on a near-black ground, the Pricke and the wordmark shoalmark at the top left; at the right, "hail · the open protocol for people and agents", then "Give agents the work. Keep the decision." with a pink line under the second sentence; shoalmark.tools at the bottom right.
- `header-founder`: A founder's profile header: the top on a near-black ground, "The night shift" and the hour 23:14 in large type, "hail · shoalmark.tools" at its right; below, on warm paper, "Give agents the work. Keep the decision."
- `cover`: A profile cover on warm paper: "hail · the open protocol for people and agents", "Give agents the work. Keep the decision.", "Every hand-off leaves a record of who asked, what was checked, and who decides.", and shoalmark.tools with the Pricke at the bottom right.
- `link-preview`, `repository-card`: shoalmark's share card: on a near-black ground, the Pricke and the wordmark shoalmark at the top left; "hail v0.2.0 · the open protocol for people and agents"; "Give agents the work. Keep the decision." with a pink line under the second sentence; shoalmark.tools at the bottom left.
