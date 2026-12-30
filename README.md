# shoalmark brand

shoalmark's logo files, its bot faces, its people icons, the Owner's profile picture, its social images and the words to describe it,
for listings, articles and directories. Take what you need; you don't need to ask for the uses below. How the marks may
be used is in [Using the marks](#using-the-marks).

## What's here

| Folder | Holds | Take it for |
|---|---|---|
| `mark/` | the Pricke alone, shoalmark's mark: a light version and a dark one (for light and for dark grounds), black and white, as SVG, and PNG at 64 to 1024 px; and a square tile, the green Pricke (`#bccd8f`) on the dark ground, at 512 and 1024 px; and `mark/small/`, the pixel Pricke drawn for 16 and 32 px, light (`#526214`) and green (`#bccd8f`), as SVG and PNG, with a sheet that compares it with the marks of today at those sizes | **a listing's square icon:** the tile. **An icon on your own ground:** the light mark on white and light pages, the dark mark on dark pages, or black or white |
| `lockup/` | the Pricke with the wordmark *shoalmark*: a light version and a dark one, and in one colour, black or white, as SVG, and PNG 876 and 1606 px wide; and the hero lockups, `lockup-hero-light` and `lockup-hero-dark`, the lockup with the three-beat claim *Give agents the work. Keep the decision. Enjoy what you accomplish together.* under it in a compact two-line layout (`1606 × 421` and `876 × 230`, displaying at `720 × 189` px or less), for light and for dark grounds, as outlined SVG and transparent PNG | **a page on white or light:** the light lockup. **A dark page:** the dark lockup. **Print in one colour:** black or white. **The hero lockup:** `lockup-hero-light` on light grounds, `lockup-hero-dark` on dark ones |
| `wordmark/` | the word *shoalmark* alone, light and dark, and black and white, as SVG, and PNG 660 and 1210 px wide | as the lockup: light on light grounds, dark on dark ones |
| `claim/` | the canonical three-beat claim lockups (`shoalmark-claim-dark`, `shoalmark-claim-light`) in four-line size B layout, as outlined SVG and 1× (`861 × 500`) and 2× (`1722 × 1000`) PNG | quoting the claim standalone on dark (`#0D1720`) or light (`#F8F4E3`) grounds |
| `clearspace/` | `shoalmark-clearspace-and-sizes.png`, the clear space and the smallest sizes | see [Clear space and smallest sizes](#clear-space-and-smallest-sizes) |
| `avatars/` | the bot faces: the seven app faces, one face for each agent seat, and the organisation's face, as SVG and PNG at 1024 px, and a sheet of all twenty | an avatar for an app, a seat or the organisation: see [The bot faces](#the-bot-faces) |
| `people/` | the profile picture of @holgo99, the Owner, at 400, 800 and 1200 px; the five people icons, plain and lit, as SVG and as PNG at 20, 200 and 400 px for dark and light grounds, and a sheet of all five | the Owner's profile picture, and beside a quote or an article; the icons wherever a page shows people beside the bots: see [The profile picture](#the-profile-picture) and [The people icons](#the-people-icons) |
| `social/` | the brand's and personal X headers, personal and company LinkedIn banners, safe-zone overlays, the link preview and the version-free repository card | see [Social images](#social-images) |
| `fonts/` | Inter, IBM Plex Mono, and Adobe's official unmodified Source Serif 4 Variable `4.005R` TrueType pair (`.ttf`) and TrueType WOFF2 pair (`.ttf.woff2`), with their SIL OFL 1.1 licences | setting the claim or rendering web and app surfaces with the pinned fonts |

The logo files are named `shoalmark-<part>-<variant>.<ext>`, for example `shoalmark-lockup-dark-1606.png`. Their SVGs
need no font: the letters are outlines. `kit-contact-sheet.png` shows every logo file at a glance.

## Colours

shoalmark's colours are Direction B's, matching the `shoalmark.tools` stylesheet (`css/site3.css`): warm paper in a light setting, a continuous dark in a dark one, the
film's dark for the hero, the top bar and the footer in every setting, mint for checked work and the first step, and
pink only for what waits for a person.

| Name | Token | Value | Where |
|---|---|---|---|
| the film | `--film` | `#05090d` | the hero, the top bar and the footer, in every setting; the bot faces' ground |
| the wall | `--wall` | `#07111b` | the reading body's ground, dark |
| the page | `--page` | `#0d1720` | a raised dark ground |
| the card | `--card`, `--card2` | `#132536`, `#15293d` | cards on the dark |
| the light ink | `--i1` | `#d9e4ec` | text on the dark; `--i2` and `--i3` are it at 76 % and 58 % |
| the paper | `--paper` | `#f8f4e3` | the reading body's ground, light: warm paper |
| the sheet | `--sheet` | `#fbfbf7` | cards on the paper |
| the ink | `--ink` | `#10202e` | text on the paper; `--ink2` and `--ink3` are it at 78 % and 64 % |
| mint | `--go` (dark), `--go-l` (light) | `#4fd1a1`, `#17734f` | checked work and the first step; text on mint: `--on-go` `#0d1720` |
| pink | `--owed` (dark), `--owed-l` (light) | `#ee92d4`, `#a0156e` | only what waits for a person |
| the Pricke's green | `--pricke` | `#bccd8f` | the Pricke |
| sand | `--sand` | `#f1e1b0` | quotes on the dark; the highlight on the paper |
| help | `--help` | `#8fb9f3` | help and hints |

### Three-beat claim colour modes (D62b)

Every surface carrying the three-beat claim (*Give agents the work. Keep the decision. Enjoy what you accomplish together.*) uses these exact flat grounds and inks in both modes (minimum contrast 6 : 1; never put `#795611` on a dark ground):

| Role | Dark mode | Light mode |
|---|---|---|
| Ground | `#0D1720` | `#F8F4E3` |
| Opening (Inter 600, `-0.03 em`) | `#D9E4EC` | `#10202E` |
| Closing (Source Serif 4 Variable, `wght` 475, `opsz` 24, `-0.015 em`, only *together.* in true italic) | `#F1E1B0` | `#795611` |

### The frozen tracker's colours

These are the old shoalmark theme's light and dark tokens. They stay the frozen tracker's (tracker.shoalmark.tools),
and the logo files keep the colours they are drawn in; for new work, use Direction B's above.

| Name | Token | Light | Dark | Where |
|---|---|---|---|---|
| the Watt's green | `--watt` | `#526214` | `#bccd8f` | the Pricke; the agents' colour |
| the ink | `--ink` | `#10202e` | `#d9e4ec` | the wordmark and text |
| the ground | `--bg` | `#fbfbf7` | `#0d1720` | the page behind them |
| the land's sand | `--land` | `#f1e1b0` | `#e8d4a0` | the person's colour |
| the drying line | `--drying` | `#9aae57` | `#b8c98c` | *shoalmark.tools* on the cards |
| the film's ground | — | — | `#05090d` | the bot faces' ground |

For one colour, use black (`#1a1a1a`) on light grounds and white (`#ffffff`) on dark ones.

## The face

**The wordmark's face** is IBM Plex Mono at weight 600, © 2017 IBM Corp., under the SIL Open Font License 1.1.
- The logo SVGs carry it as outlines, so they need no font.
- Its licence is in `OFL-IBM-Plex-Mono.txt` at this repository's root.
- **The claim's closing sentence** uses **Source Serif 4 Variable**, release `4.005R`, © Adobe, under the SIL Open Font License 1.1 (`OFL-Source-Serif-4.txt` at this repository's root).
- **Unmodified font rule:** `fonts/` ships Adobe's official, unmodified `4.005R` TrueType pair (`SourceSerif4Variable-Roman.ttf`, `SourceSerif4Variable-Italic.ttf`) and TrueType WOFF2 pair (`SourceSerif4Variable-Roman.ttf.woff2`, `SourceSerif4Variable-Italic.ttf.woff2`). Do not subset, convert, statically cut, or rename these files. Set both axes explicitly: `wght` 475 and `opsz` 24 fixed, letter spacing `-0.015 em`, with only *together.* (including its full stop) in true italic.
- **Once per surface:** Source Serif 4 Variable appears at most once per surface, exclusively for the closing sentence of the claim. Keep opening lines in Inter 600 (size B: `0.875` of the closing size, `-0.03 em`) and quiet labels in IBM Plex Mono.
- The SVGs in `lockup/`, `claim/`, and `social/` carry all letters as outlined paths, so they never fall back to another font; `fonts/` holds the unmodified fonts and licences (`LICENSE-sans.txt`, `LICENSE-mono.txt`, and root `OFL-Source-Serif-4.txt`).

## Writing the name

- **shoalmark,** always lowercase, even at the start of a sentence.
- **shoalmark.tools** for the family of building blocks, and for the site.
- **The blocks,** as written: ⌜skills⌟ and ⌜hail⌟, or plain `skills` and `hail` where the corner marks can't be set.
- **hail,** always lowercase, is the protocol: no "/1" and no number in its name.
- **hail v0.2.0** is the release: give the version only where the release is meant.

## Clear space and smallest sizes

- **Leave 8 Pricke units of clear space round every file.** `clearspace/shoalmark-clearspace-and-sizes.png` draws it,
  with the smallest size each file stays sharp at.
- **At 16 and 32 px,** use `mark/small/`: there the pixel Pricke is drawn on its own grid, one pixel to a unit at 16 px and two at 32 px, so every pixel lands whole.
- **The Pricke is a 16-unit pixel drawing.** The large drawing's point sits on a half unit, so scale it by even multiples
  of its grid, as the mark's PNGs are; `mark/small/` keeps whole units.
- **Claim lockups (`claim/`):** keep at least 56 px of flat ground margin at 1× (112 px at 2×) around the four-line claim block, or at least half the closing sentence's cap height on every side when scaling. Keep "accomplish together." on one line.

## Please don't

- stretch or squash any file;
- recolour it beyond the colours above;
- add effects: shadows, glows, outlines or gradients;
- redraw the Pricke, smooth its pixels, or set *shoalmark* in another face;
- set the mark on a busy picture without the tile.

## The bot faces

`avatars/` holds shoalmark's bot faces, non-pixelated, from the faces of hail's app designs (round 9.4). They replace
the pixel seat icons that `seats/` held. **Each SVG is the source**; the PNG beside it is its export at 1024 × 1024 px.

| Folder | Files | Use |
|---|---|---|
| `avatars/apps/` | `app-<kind>.svg`, `app-<kind>-1024.png`: planner, builder, reviewer, research, go-to-market, designer, auditor | the seven shoalmark apps, one to a kind |
| `avatars/seats/` | `<seat>.svg`, `<seat>-1024.png`, one to a seat | each agent's own account or profile |
| `avatars/org/` | `shoalmark-org.svg`, `shoalmark-org-1024.png` | the organisation's account and the brand's own profile |
| `avatars/` | `avatars-sheet.png` | all twenty at a glance, with their names |

- **One system.** Every face is a smooth head with two calm dark eyes (`#10202e`) on the film's ground (`#05090d`),
  with a soft glow and a thin ring of its colour. A round crop keeps the whole face.
- **A head for each kind.** planner: squircle; builder: hexagon; reviewer: drop; research: pill; go-to-market: speech
  bubble; designer: capsule; auditor: shield; coordinator: circle; oracle: diamond.
- **The apps are shoalmark's,** so they wear their kind's head in the Pricke's green (`#bccd8f`). **The seats are
  agents,** so each wears its kind's head in a colour of its own, and no two seats share a face.

| Seat | Name | Kind | Colour |
|---|---|---|---|
| `org.coordinator` | Berthy | coordinator | `#e3a06b` |
| `org.oracle` | Oracle | oracle | `#a593d6` |
| `audit.auditor` | Rappa | auditor | `#8d9aa6` |
| `rust.planner` | Capt. Mike | planner | `#e0897f` |
| `rust.builder` | Ferro | builder | `#dcc27a` |
| `rust.reviewer` | Rook | reviewer | `#7cc3ad` |
| `org.designer` | Forma | designer | `#8eafdc` |
| `tool.planner` | Capt. Pype | planner | `#7cc3ad` |
| `tool.builder` | Bob | builder | `#8eafdc` |
| `brand-comms.planner` | Capt. Kern | planner | `#a593d6` |
| `brand-comms.designer` | Hue | designer | `#dcc27a` |
| `brand-comms.go-to-market` | Ink | go-to-market | `#e0897f` |

- **For an avatar,** take the `-1024.png` and let the network scale it down; the faces carry no type.
- **Source files.** Each SVG in `avatars/` is the source for its companion `-1024.png` export.

## The people icons

`people/` holds five people icons: one for each part a person plays beside the bots. Each is a flat figure on a sand
disc, ringed in ink.

| Icon | Who it stands for |
|---|---|
| `person-owner` | the Owner, who signs: plain shoulders marked with a sand diamond signet, and the fingerprint seal on the ring; in the app, the Owner's own photo where set, otherwise this mark |
| `person-decider` | a decider: whose word counts in a scope, within grants the Owner signed |
| `person-collaborator` | a collaborator, with a visitor's badge: who offers work |
| `person-several` | several people at once |
| `person-user` | a user: who asks |

- **The seal.** Only the Owner and deciders carry the fingerprint seal: it stands for a signed identity.
- **Plain and lit.** Each icon comes plain and lit (`-lit`, ringed: the person is acting), as an SVG, the source, and
  as PNG at 20, 200 and 400 px: for a dark ground as `person-<who>-200.png`, for a light one as
  `person-<who>-light-200.png`. `people-icons-sheet.png` shows the five, plain over lit.
- **Apart from the bots.** A person's icon differs from every bot's face in shape, not only in colour, at every size
  measured, from 12 to 64 px.

## The profile picture

The Owner's profile picture is the portrait of @holgo99, the Owner of shoalmark.tools, in three sizes:

| File | Size |
|---|---|
| `people/holgo99-portrait-400.jpg` | 400 × 400 px, as the blog publishes it |
| `people/holgo99-portrait-800.jpg` | 800 × 800 px |
| `people/holgo99-portrait-1200.jpg` | 1200 × 1200 px |

Use it as @holgo99's profile picture, on the site and on shoalmark's own pages, beside a quote from @holgo99, or in an
article about shoalmark, credited as @holgo99.

## Social images

`social/` holds shoalmark's profile banners, safe-zone overlays, link preview and version-free repository card in the D62b three-beat claim palette. Every banner SVG uses outlined paths (no font fallback), and the PNG beside it is its raster export. See [`social/README.md`](social/README.md) for safe zones, sources and alt text.

| Files | Size | Use |
|---|---|---|
| `header-brand.svg`, `-1500x500.png` | 1500 × 500 (3 : 1) | shoalmark's X profile header (dark D62b) |
| `header-founder.svg`, `-1500x500.png` | 1500 × 500 (3 : 1) | personal X profile header (light D62b, no name or handle) |
| `cover.svg`, `-1584x396.png` | 1584 × 396 (4 : 1) | personal LinkedIn profile cover (light D62b) |
| `cover-brand.svg`, `-1128x191.png`, `-2256x382.png` | 1128 × 191 and 2256 × 382 | shoalmark's LinkedIn company page banner (dark D62b) |
| `safe-zones/*.png` | matching sizes | safe-zone overlays showing profile picture and crop exclusions |
| `link-preview-1200x630.png` | 1200 × 630 | the site's link preview |
| `repository-card-1200x630.png` | 1200 × 630 | version-free repository social preview |

## Describing shoalmark

The descriptions are in [`descriptions.md`](descriptions.md), in three lengths, ready to paste, with the links.

## Using the marks

Use these files unchanged to refer to shoalmark, for example in a listing, a directory, an article or a talk. For any
other use, ask first. Using them must not suggest that shoalmark endorses, sponsors or partners with you unless it
does, and no one may use the name shoalmark or the Pricke as their own product's name or logo.

These terms cover the shoalmark name and its marks. The code licence of the shoalmark repositories, Apache-2.0 OR MIT,
grants no rights to them; files that are also kept there keep the licence they carry there.
