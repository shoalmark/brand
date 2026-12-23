# Hail for Mac Floating-Island Dock — Unframed Bot Faces Handoff

Target surface: Hail for Mac floating-island dock and composer  
Asset count: **31 active `shoalmark/brand` bot faces** (7 `apps`, 22 `seats`, 2 `ecosystem`) × 2 formats = **31 SVGs + 31 @3x PNGs**

## 1. Asset Geometry & Canvas Spec
- **ViewBox:** `viewBox="0 0 1024 1024"` (`width="1024" height="1024"`)
- **Background:** 100% transparent (outer `#05090d` backdrop and `#15293d` rounded-square tile + border removed)
- **Optical fill:** **85.2%–90.2%** on dominant axis (~872–923 units of 1024), uniform ~5%–7.4% optical padding:
  - Compact/high-area silhouettes (squircles, chamfered octagon): `85%–86%`
  - Tapered silhouettes (shields, hexagons, drops, beacon arch, clouds, gopher): `87%–88.5%`
  - Wide/tall or corner-tapered silhouettes (capsules, vertical pills, diamond, Python): `89%–90.2%`
- **Optical anchor / center:** `(512, 512)` so `1.5×–1.8×` spring magnification scales cleanly from center with zero clipping.
- **Part IDs:** Every SVG exposes `id="head"`, `id="eye-left"`, and `id="eye-right"` for native SwiftUI layer splitting (see `UNFRAMED-STATES-SPEC.md` §4).
- **Flat vector discipline:** Zero gradients, zero glow, zero shadows, zero `stroke` outlines/borders. `#ee92d4` pink is strictly excluded from all bot faces (reserved for the human boundary).
- **Raster fallback:** `png256/<category>/<face>.png` — `256×256` RGBA transparent PNGs ready for Xcode Asset Catalog `@3x` slots.

## 2. Human vs. Bot Shape Distinction (Converted Circular Faces)
Humans remain round `#f1e1b0` sand-disc silhouettes. With the outer dark rounded-square tile removed, every bot face holds a non-circular outer silhouette at `16 / 24 / 32 / 64 px`. Three faces were updated:

| Face | Previous Silhouette | Updated Unframed Silhouette |
| --- | --- | --- |
| `seats/org.coordinator.svg` (**Berthy**) | `<circle cx="20" cy="20" r="13.0">` | **Tabbed soft squircle** (`840×840 rx=260` + symmetric ear-tabs `912×280 rx=88`, flat `#e3a06b`) |
| `seats/brand-comms.planner.svg` (**Capt. Kern**) | `<circle cx="256" cy="256" r="228">` with stroke | **Layered soft squircle** (outer `#a593d6` `872×872 rx=264`, inset `#0b1219` `768×768 rx=212`, zero stroke) |
| `seats/brand-comms.go-to-market.svg` (**Ink**) | Near-circular organic oval pebble | **Soft squircle-pebble** (`892×832 rx=260`, flat `#1cc980`, tilted `#10202e` pill eyes) |

All other 28 faces already use non-circular geometric silhouettes (shield, hexagon, horizontal capsule, speech bubble, squircle, vertical pill, drop, beacon arch, diamond, chamfered octagon, cloud + role cue, Go gopher with ears, Python interlocking marks).

## 3. Floating-Island Dock Magnification Spec (macOS / SwiftUI)
- **Rest icon size:** `28–32 pt` (recommended default `30 pt`)
- **Scale states:**
  - Rest: `1.0×`
  - Hover: `1.5×`
  - Active / Talking: `1.75×` (hard ceiling `1.8×`)
- **Anchor:** `UnitPoint.center` (matches `(512, 512)` optical center)
- **Vertical lift:** `-6 pt` on hover, `-8 pt` to `-10 pt` on active/talking so the magnified face rises cleanly above the dock pill baseline
- **Spring curve (SwiftUI):** `.spring(response: 0.28, dampingFraction: 0.72)` (respect `accessibilityReduceMotion`: snap scale/lift without bounce or hold `1.15×` subtle highlight)
- **Overflow / clipping requirement:** Set `clipsToBounds = false` (AppKit) / omit `.clipped()` (SwiftUI) on the floating-island pill container and icon stack so magnified faces pop above the top edge of the pill with zero clipping. Keep `24–28 pt` transparent headroom in the floating window frame above the pill.
- **Board surface boundary:** Per `design-guide.md` §2.8, Board surfaces remain static; magnification and 9-state motion apply only to native Hail apps / active surfaces.

## 4. Attribution & Colour Preservation
- **Go gopher (`ecosystem/go.svg`):** Go gopher design by Renee French, licensed under Creative Commons Attribution 4.0 (CC BY 4.0). Preserved in `<desc>` and `<metadata>`.
- **Python (`ecosystem/python.svg`):** Preserves brighter `#4B8BBE` on dark with `#e5c86b` gold accent.
