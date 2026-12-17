# shoalmark brand

shoalmark's logo files, its bot faces, its people icons, the Owner's profile picture, its social images and the words to describe it,
for listings, articles and directories. Take what you need; you don't need to ask for the uses below. How the marks may
be used is in [Using the marks](#using-the-marks).

## What's here

| Folder | Holds | Take it for |
|---|---|---|
| `mark/` | the Pricke alone, shoalmark's mark: a light version and a dark one (for light and for dark grounds), black and white, as SVG, and PNG at 64 to 1024 px; and a square tile, the green Pricke (`#bccd8f`) on the dark ground, at 512 and 1024 px | **a listing's square icon:** the tile. **An icon on your own ground:** the light mark on white and light pages, the dark mark on dark pages, or black or white |
| `lockup/` | the Pricke with the wordmark *shoalmark*: a light version and a dark one, and in one colour, black or white, as SVG, and PNG 876 and 1606 px wide; and `lockup-hero`, with the landing's two shadows, for dark grounds | **a page on white or light:** the light lockup. **A dark page:** the dark lockup. **Print in one colour:** black or white |
| `wordmark/` | the word *shoalmark* alone, light and dark, and black and white, as SVG, and PNG 660 and 1210 px wide | as the lockup: light on light grounds, dark on dark ones |
| `clearspace/` | `shoalmark-clearspace-and-sizes.png`, the clear space and the smallest sizes | see [Clear space and smallest sizes](#clear-space-and-smallest-sizes) |
| `avatars/` | the bot faces: the seven app faces, one face for each agent seat, and the organisation's face, as SVG and PNG at 1024 px, and a sheet of all twenty | an avatar for an app, a seat or the organisation: see [The bot faces](#the-bot-faces) |
| `people/` | the profile picture of @holgo99, the Owner, at 400, 800 and 1200 px; the five people icons, plain and lit, as SVG and as PNG at 20, 200 and 400 px for dark and light grounds, and a sheet of all five | the Owner's profile picture, and beside a quote or an article; the icons wherever a page shows people beside the bots: see [The profile picture](#the-profile-picture) and [The people icons](#the-people-icons) |
| `social/` | the profile header, the repository card and the link previews | see [Social images](#social-images) |

The logo files are named `shoalmark-<part>-<variant>.<ext>`, for example `shoalmark-lockup-dark-1606.png`. Their SVGs
need no font: the letters are outlines. `kit-contact-sheet.png` shows every logo file at a glance.

## Colours

The colours come from the shoalmark theme, as its light and dark tokens give them.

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
- The SVGs in `social/` embed the font itself, so its licence travels with them, in `OFL-IBM-Plex-Mono.txt` at this
  repository's root.

## Writing the name

- **shoalmark,** always lowercase, even at the start of a sentence.
- **shoalmark.tools** for the family of building blocks, and for the site.
- **The blocks,** as written: ⌜skills⌟ and ⌜hail/1⌟, or plain `skills` and `hail/1` where the corner marks can't be
  set. The "/1" is part of hail's name, not a version.

## Clear space and smallest sizes

- **Leave 8 Pricke units of clear space round every file.** `clearspace/shoalmark-clearspace-and-sizes.png` draws it,
  with the smallest size each file stays sharp at.
- **The Pricke is a 16-unit pixel drawing.** Scale it only by whole multiples of its grid, as the PNGs are.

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
- **These are copies.** Every file matches, byte for byte, the avatar pack filed in the shoalmark org repository at
  commit `f7f242a4`, in `go-to-market/p2bg9r/site-r3/track-a/site-r3/brand/avatars/` (the sheet from its `sheets/`),
  which stays their source, with the alt text for each face. Check a copy against it by its sha256.

## The people icons

`people/` holds five people icons: one for each part a person plays beside the bots. Each is a flat figure on a sand
disc, ringed in ink.

| Icon | Who it stands for |
|---|---|
| `person-owner` | the Owner, who signs: in glasses and a turtleneck |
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

`social/` holds shoalmark's images for profiles and link previews. Each SVG is the source, and the PNG or JPEG beside
it is its export. Its own README gives the details.

| Files | Size | Use |
|---|---|---|
| `profile-header.svg`, `.jpg`, `.png` | 1500 × 500 (3 : 1) | a profile's header |
| `profile-header-shoalmark_tools.svg`, `.jpg`, `.png` | 1500 × 500 (3 : 1) | the header of @shoalmark_tools on X. Alt text: shoalmark's profile header. At the top left, the wordmark: lowercase shoalmark with the Pricke in the Watt's green. Under it, in the land's sand: "the trust fall written out". On the right, a strip of the landing's own chart, the record of 9 October 2026, its wreck sprites standing where the page draws them, fading into the dark. At the bottom right: shoalmark.tools. |
| `repository-card.svg`, `.png` | 1280 × 640 (2 : 1) | a repository's social preview |
| `link-preview-en.svg`, `.png`; `link-preview-de.svg`, `.png` | 1200 × 630 | the site's link preview, in English and in German |

## Describing shoalmark

The descriptions are in [`descriptions.md`](descriptions.md), in three lengths, ready to paste, with the links.

## Using the marks

Use these files unchanged to refer to shoalmark, for example in a listing, a directory, an article or a talk. For any
other use, ask first. Using them must not suggest that shoalmark endorses, sponsors or partners with you unless it
does, and no one may use the name shoalmark or the Pricke as their own product's name or logo.

These terms cover the shoalmark name and its marks. The code licence of the shoalmark repositories, Apache-2.0 OR MIT,
grants no rights to them; files that also live there keep the licence they carry there.
