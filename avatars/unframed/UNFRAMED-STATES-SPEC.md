# Unframed Bot Faces — Native 9-State Specification

Applies to all 31 active unframed `shoalmark/brand` bot faces (`svg/{apps,seats,ecosystem}/*.svg`, `viewBox="0 0 1024 1024"`, transparent background) on active native Hail app surfaces (floating-island dock, composer, status strips).  
Per `design-guide.md` §2.8, Board surfaces remain static.

All coordinates below are in the `1024×1024` SVG viewBox (scale proportionally by `iconPt / 1024` in SwiftUI). Zero gradients, zero glow, zero drop shadows. `#ee92d4` pink is strictly reserved for the human boundary (`wperson`).

---

## 1. Badge Placement, Size & Knockout Halo (All 31 Faces)

### Unified Anchor Rule (Zero Per-Silhouette Offset Table Required)
- **Primary anchor (5 badged states: `wperson`, `wbot`, `done`, `unknown`, `declined`):** Bottom-right corner of the `1024×1024` frame:
  - Badge box: `x = 648, y = 648, width = 344, height = 344, rx = 96` (center `(820, 820)`, `33.6%` of icon size — `~10.7 pt` at `32 pt`, `~8.1 pt` at `24 pt`, `~5.4 pt` at `16 pt`).
- **Top-right anchor (`asleep` only):** Top-right corner so the `z` rises naturally above the crown without colliding with the dock baseline:
  - Badge box: `x = 648, y = 32, width = 344, height = 344, rx = 96` (center `(820, 204)`).
- **Why one unified rule covers all 31 faces:** Every face is optically centered at `(512, 512)` with `85.2%–90.2%` fill. On tapered silhouettes (diamond `org.oracle`, shield `audit.auditor`/`app-auditor`, drop, gopher, Python), the bottom-right quadrant nests cleanly into the silhouette corner without obscuring `eye-left` or `eye-right`. On bottom-right-cued faces (`brand-comms.designer`, `brand-comms.reviewer`), the knockout halo cleanly separates the badge from the role cue while keeping the cloud silhouette and eyes 100% unobstructed.

### Host-Surface Knockout Halo (No Glow)
- Draw a flat rounded-square backing behind every badge in the **exact host surface colour** (`#0d1720` in the dark dock pill, `#07111b` on dark wall, `#fbfbf7` or `#f8f4e3` on light paper):
  - Knockout box: outset by `+44` units (`4.3%` of viewBox; clamp to minimum `1.5 pt` on screen at `16 pt`):
    - Bottom-right: `x = 604, y = 604, width = 432, height = 432, rx = 128`
    - Top-right (`asleep`): `x = 604, y = -12, width = 432, height = 432, rx = 128`

### Per-State Badge Spec (`IBM Plex Mono`, Weight `600`)
Text badges use `font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace; font-weight: 600; font-size: 224` (`21.9%` of viewBox; optical baseline `centerY + 78`).

| State | Glyph | Anchor | Dark Fill / Ink | Light Fill / Ink / Edge | Notes |
| --- | --- | --- | --- | --- | --- |
| `wperson` | `!` | Bottom-right | `#ee92d4` / `#10202e` | `#ee92d4` / `#10202e` / none | Strictly human-boundary pink. Attentive `-14` unit upward eye poise. |
| `wbot` | `···` | Bottom-right | `#15293d` / `#d9e4ec` | `#eef2f5` / `#10202e` / `1 pt #10202e` | 3 dots `r = 28` at `cx = 744, 820, 896`, `cy = 820`; left-to-right opacity wave (`2.8 s`). |
| `done` | `✓` | Bottom-right | `#4fd1a1` / `#10202e` | `#4fd1a1` / `#10202e` / none | Polyline `M744 824 L796 876 L898 764`, `stroke-width = 34`, round cap/join; `0.55 s` draw-in. |
| `unknown` | `?` | Bottom-right | `#0d1720` / `#d9e4ec` | `#fbfbf7` / `#10202e` / dashed `#10202e` | Dashed inner border `stroke-width = 24`, `dasharray = 44 28` (`#8d9aa6` dark / `#10202e` light). |
| `asleep` | `z` | Top-right | `#15293d` / `#9bb0c2` | `#eef2f5` / `#10202e` / `1 pt #10202e` | Optional secondary `z` (`font-size: 132`) drifting `-72` units above in headroom (`3.8 s`). |
| `declined` | `—` | Bottom-right | `#d9534f` / `#fbfbf7` | `#d9534f` / `#fbfbf7` / none | Bar rect `x = 736, y = 800, width = 168, height = 40, rx = 20`. Steady (zero strobe). |

---

## 2. Unframed State Cues (No Tile Container)

### `unknown` (Replaces Dashed Tile Border)
Do **not** draw a dashed outer square around the unframed face (which would re-introduce the removed tile frame). Use two clean native signals:
1. **Dimmed face:** Set `id="head"`, `id="eye-left"`, and `id="eye-right"` to `opacity: 0.58` (gentle breath `0.50 ↔ 0.65` over `3.2 s`; static `0.58` under Reduce Motion).
2. **Dashed-rim `?` badge:** Bottom-right `344×344 rx=96` badge with `stroke-width = 24, stroke-dasharray = "44 28"` and host-surface knockout halo.

### `waking` (3 Geometric Wake Rays Above Crown)
Anchored in the top headroom directly above the `1024×1024` crown (requires `clipsToBounds = false` / no `.clipped()` — already required for dock magnification):
- **Center ray:** `(512, -128) → (512, -28)` (length `100`, `stroke-width = 32`, round cap)
- **Left ray (`-28°`):** `(356, -98) → (404, -14)` (length `96`, `stroke-width = 32`, round cap)
- **Right ray (`+28°`):** `(668, -98) → (620, -14)` (length `96`, `stroke-width = 32`, round cap)
- **Colour:** `#bccd8f` (Pricke) on dark; `#526214` (Watt's green) on light.
- **Motion (`2.0 s` loop):** Staggered opacity/scale pulse on the 3 rays + alert widened eyes (`scale(1.16)` on `eye-left` and `eye-right`). Reduce Motion: static rays at `0.95` opacity + alert eyes.

### `working` (3-Tick Step Bar Above Crown)
Anchored centered in the same top headroom band (`y = -96`, total span `328 × 40`):
- **Tick 1:** `x = 348, y = -96, width = 88, height = 40, rx = 20`
- **Tick 2:** `x = 468, y = -96, width = 88, height = 40, rx = 20`
- **Tick 3:** `x = 588, y = -96, width = 88, height = 40, rx = 20`
- **Colour:** Active tick `#bccd8f` (dark) / `#526214` (light); inactive ticks same colour at `0.28` opacity (dark) / `0.25` opacity (light).
- **Motion (`1.8 s` loop):** Sequential 1 → 2 → 3 active tick step + narrowed eyes (`scaleY(0.72)`) scanning horizontally `±18` units + subtle `-7` unit vertical cadence. Reduce Motion: narrowed centered eyes + static 3-tick bar.
- **Zero-headroom fallback (tight `16 pt` rows):** Omit external top ticks and keep the narrowed scanning eyes (or inset ticks at `y = 24` with a host-surface knockout backing).

### Resting & Eye-Only Reference (`rest`)
- **`rest` (`5.2 s` loop):** Periodic ocular blink at `92.5%` (`scaleY(0.14)` around each eye's own center/tilt axis); steady `head`, zero badge. Reduce Motion: static open eyes.

---

## 3. Light Theme Check (`#fbfbf7` / `#f8f4e3` Paper, Unframed)

Measured contrast of all 31 unframed head fills against light paper (`#fbfbf7` / `#f8f4e3`) vs. dark dock (`#0d1720`):

1. **7 App faces (`apps/*.svg`, `#bccd8f` on dark):**
   - `#bccd8f` measures `10.57:1` on `#0d1720`, but only `1.65:1` on `#fbfbf7` (`1.55:1` on `#f8f4e3`).
   - **Light-theme rule:** Swap `id="head"` fill from `#bccd8f` → **`#526214` (Watt's green, `6.82:1` vs. `#fbfbf7`)**, and swap `eye-left`/`eye-right` fill from `#10202e` → **`#fbfbf7`**.
2. **Pale seat fills on light (`< 2.5:1` vs. `#fbfbf7`):**
   - Ochre `#dcc27a` (`org.go-to-market`, `rust.builder`): `1.68:1`
   - Cloud grey `#b2b6ba` (`brand-comms.designer`): `1.97:1`
   - Teal-mint `#7cc3ad` (`org.research`, `rust.reviewer`, `tool.planner`): `1.97:1`
   - Cerulean `#8db8d8` (`brand-comms.translator`): `2.03:1`
   - Emerald `#1cc980` (`brand-comms.go-to-market`): `2.08:1`
   - Terracotta `#e3a06b` (`org.coordinator`, `org.reviewer`, `rust.designer`): `2.13:1`
   - Sky blue `#8eafdc` (`org.data`, `org.designer`, `tool.builder`): `2.17:1`
   - Muted plum `#c99bc2` (`brand-comms.research`): `2.26:1`
   - Slate cloud `#9daab8` (`brand-comms.reviewer`): `2.28:1`
   - **Light-theme rule:** Base SVGs remain stroke-free. On light surfaces (`#fbfbf7` / `#f8f4e3`), SwiftUI applies a crisp **`1 px` (`0.5–1 pt`) ink hairline (`#10202e` at `0.20` opacity)** along `id="head"` (zero shadow/glow) so every unframed seat silhouette holds a sharp editorial edge on paper.
3. **High-contrast / ecosystem faces on light:**
   - **Python (`ecosystem/python.svg`):** `#4B8BBE` measures **`3.53:1`** on `#fbfbf7` (`3.32:1` on `#f8f4e3`) and `4.94:1` on `#0d1720` — keep `#4B8BBE` unchanged across both themes; the `1 px` `#10202e` (`0.20` opacity) light-mode hairline defines the lower `#e5c86b` gold snake cleanly.
   - **Go gopher (`ecosystem/go.svg`):** `#00ADD8` (`2.54:1` on `#fbfbf7`) reads cleanly; its `#fbfbf7` sclera sits inside the cyan head and never touches the paper edge.
4. **Cues & badges on light:**
   - `waking` rays and `working` 3-tick bar swap `#bccd8f` → **`#526214`**.
   - Light-surface badges (`wbot`, `unknown`, `asleep`) carry a **`1 pt` `#10202e` ink edge**.

---

## 4. Part ID Contract (All 31 SVGs)

Every single SVG in `svg/{apps,seats,ecosystem}/*.svg` exposes **exactly three part IDs** so SwiftUI can split head vs. eyes deterministically without inspecting fill colours:

- **`id="head"`** — Full outer head silhouette (single `<path>` or `<rect>`, or a `<g id="head">` wrapping multi-shape heads: Berthy's tabbed squircle, Capt. Kern's layered lavender+obsidian squircle, Hue/Steffen's cloud + bottom-right role cue, Go's ears + body + snout/teeth, and Python's two interlocking snakes + lower-snake `#10202e` tail dot).
- **`id="eye-left"`** — Left eye element (`<rect>`, or `<g id="eye-left">` sclera+pupil pair on `ecosystem/go.svg`).
- **`id="eye-right"`** — Right eye element (`<rect>`, or `<g id="eye-right">` sclera+pupil pair on `ecosystem/go.svg`).

### Ecosystem & Tilted-Eye Notes for SwiftUI
- **`ecosystem/go.svg`:** `id="eye-left"` and `id="eye-right"` are `<g>` elements containing each eye's white sclera `<circle>` and dark pupil `<circle>`. Apply blink (`scaleY`), widen (`scale`), and glance (`translateX`) to each `<g>` around its own bounding-box center.
- **`ecosystem/python.svg`:** `id="eye-left"` and `id="eye-right"` are the two upper-snake `#fbfbf7` pill `<rect>`s. The lower-snake `#10202e` `<circle>` is part of `id="head"` and must not blink.
- **Tilted Grok Bot pill eyes (`brand-comms.planner`, `brand-comms.go-to-market`, `brand-comms.designer`, `brand-comms.reviewer`):** Each eye carries its own `rotate(-35.5 ...)` or `rotate(-26.8 ...)` transform. Apply blink `scaleY(0.14)` in the eye's **local rotated coordinate space** around its own center so the blink closes cleanly along the tilted pill axis.

---

## 5. Attribution
- **Go gopher (`ecosystem/go.svg`):** Design by Renee French, licensed under Creative Commons Attribution 4.0 (CC BY 4.0). Preserved in `<desc>` and `<metadata>`.
- **Python (`ecosystem/python.svg`):** Preserves `#4B8BBE` on dark and light with `#e5c86b` gold accent.
