# The three apps faces: part ids and the nine states

For Hue. This replaces D46d's `STATES.md`: Capt. Helm is now candidate B, with the level horizon. Kit's and Tessa's parts are D46's, unchanged. Nothing here moves yet. All nine states are drawn as one steady frame each, in `states-dark.png` and `states-light.png`; every motion below is named only.

Coordinates are in the 1024 × 1024 viewBox. **[S]** marks a value from `UNFRAMED-STATES-SPEC.md`. **[F]** marks one the spec leaves open; I took it from the kit's framed animations (`animations/generate-animations.mjs`), so that a face does the same in both forms.

## Part ids

Each SVG has exactly three: `head`, `eye-left`, `eye-right`. The eyes are upright pills in `#10202e`. Nothing is tilted, so every scale runs around the pill's own centre with no rotation.

| Face | `head` is a `<g>` of | `eye-left` centre, size | `eye-right` centre, size |
|---|---|---|---|
| Capt. Helm, `apps.planner` | the captains' soft square, and the horizon | (370.9, 515.4), 119 × 197.2 | (653.1, 515.4), 119 × 197.2 |
| Kit, `apps.builder` | box (left and right side), lid (left and right edge, top) | (364, 525), 120 × 170 | (660, 525), 120 × 170 |
| Tessa, `apps.reviewer` | drop, loupe handle, loupe rim, glass | (384, 512), 132 × 196 | (696, 518), 112 × 172 |

The `-light` files hold one more unnamed group, first inside `head`: the spec's 1 px ink hairline. If the app draws that hairline itself, use the plain file on paper too, or the line comes twice.

## What each part takes, the same for all three faces

| State | `head` | `eye-left` and `eye-right` | Cue |
|---|---|---|---|
| `rest` | steady [S] | blink to scaleY 0.14 at 92.5 % of 5.2 s [S] | none |
| `wperson` | steady | 14 up [S], scale 1.06 [F] | `!` badge, bottom right [S] |
| `wbot` | steady | glance right, between 11.7 and 18.9, 2.8 s [F] | three-dot badge, bottom right, 2.8 s wave [S] |
| `waking` | steady | scale 1.16, 2.0 s [S] | three rays above the crown [S] |
| `working` | 7 up and back, 1.8 s [S] | scaleY 0.72, scan 18 left and right, 1.8 s [S] | three ticks above the crown [S] |
| `done` | steady | scaleY 0.62 [F] | `✓` badge, bottom right, drawn in 0.55 s [S] |
| `unknown` | opacity 0.58, breath 0.50 to 0.65 over 3.2 s [S] | the same opacity [S], scaleY 0.68 [F] | `?` badge with the dashed rim, bottom right [S] |
| `asleep` | opacity 0.78, breath 10 down over 3.8 s [F] | scaleY 0.14 [F] | `z` badge, top right, 3.8 s [S] |
| `declined` | steady: the spec says no strobe, so I left out the framed version's jolt | scaleY 0.46 [F] | bar badge, bottom right, steady [S] |

## Capt. Helm, `apps.planner`

- `head` holds two flat shapes: the captains' soft square in `#5b8ff0`, and the horizon, everything below y = 704, in `#2f61c9`.
- **The horizon has no id of its own.** The spec allows exactly three ids, and a layer inside the head belongs to `head`, as Capt. Kern's dark inner square does. It never moves against the square: if it slid or tilted, it would stop being a horizon.
- The eyes have the size and the place of Capt. Mike's and Capt. Pype's. Whatever moves right on those two moves right here.

What the horizon does in each state:

| State | The horizon |
|---|---|
| `rest` | still |
| `wperson` | still; the eyes rise away from it. The badge covers its right end |
| `wbot` | still; the badge covers its right end |
| `waking` | still; the widened eyes come closest here and stay 74 units above it |
| `working` | goes 7 up and back with the head, as one piece |
| `done` | still; the badge covers its right end |
| `unknown` | fades with the head to 0.58, as one group. Do not fade the two shapes one by one, or the square shows through |
| `asleep` | fades with the head to 0.78 and breathes 10 down with it. The badge is at the top, so the whole horizon shows |
| `declined` | still; the badge covers its right end |

- Where a badge covers the right end, about three fifths of the line stays in view, from the left edge to the badge.
- `wbot` is the one tight place for the eyes. At the full glance of 18.9 the right eye just touches the badge's clear edge, by 0.1 of a unit, as it does on Capt. Mike and Capt. Pype. Stopping at 15 leaves 1 unit free.

## Kit, `apps.builder`

- Box and lid are one part. The lid does not open: that would need a fourth id, and the contract is three.
- The eyes sit on two different sides of the box. Move and scale them together, flat, as on every face; do not skew them to follow the sides.
- The lid's front edge leaves 41 units in `wperson` and 46 in `waking`.
- `asleep`: the badge covers the lid's right corner. Both eyes stay clear.
- `wbot` at the full glance: 2 units to the badge's halo.

## Tessa, `apps.reviewer`

- Loupe rim, glass and handle are part of `head`. **Only the pupil inside the glass is `eye-left`.** The glass must not blink, widen or glance.
- The two eyes differ in size by design. Give both the same scale and shift.
- The pupil stays inside the glass (radius 160) in all nine states. It reaches furthest in `wperson`, 118 from the glass's centre.
- `asleep`: both eyes close, also the one behind the glass. The badge covers part of the drop's right shoulder, not the loupe.
- `wbot` at the full glance: 1 unit to the badge's halo.

## At 16 px

The spec's fallback holds for all three: in tight rows leave out the rays and ticks above the crown and keep the eyes' change.
