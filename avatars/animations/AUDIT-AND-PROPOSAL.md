# shoalmark/brand Bot Face State Animations (9 Canonical States) — Audit & Proposal

Staged under `/workspace/brand-comms-work/bot-face-animations/`. Source repositories `/workspace/repos/brand-comms-brand` and `/workspace/repos/brand-comms-org` are untouched.

## 1. Scope Covered (31 Bot Faces × 9 Canonical States × 2 Themes = 558 SVGs)

All 31 bot faces from `shoalmark/brand#13` (commit `75ad1cc`, excluding the org mark `shoalmark-org`) are animated across all **9 canonical states** defined in `shoalmark/org` `design/bot-icon-sets/README.md` and `design/bot-icon-sets/sheets/`, in both Dark and Light variants, totaling **558 standalone self-contained SVGs**:

- **apps (7):** `app-planner`, `app-builder`, `app-reviewer`, `app-research`, `app-go-to-market`, `app-designer`, `app-auditor`
- **seats (22):** `org.coordinator`, `org.oracle`, `audit.auditor`, `rust.planner`, `rust.builder`, `rust.reviewer`, `org.designer`, `tool.planner`, `tool.builder`, `brand-comms.planner`, `brand-comms.designer`, `brand-comms.go-to-market`, `brand-comms.reviewer`, `brand-comms.research`, `brand-comms.translator`, `org.reviewer`, `org.research`, `org.go-to-market`, `org.data`, `tool.reviewer`, `tool.designer`, `rust.designer`
- **ecosystem (2):** `go`, `python`

## 2. Surfaces & Motion Boundary (`design-guide.md` §2.8)

- **Board surface stays static:** `design-guide.md` §2.8 ("Nothing moves. There is no motion but a fold opening.") still governs the Board. Do not mount animated bot faces on the Board.
- **Active surfaces only:** These animated SVGs are strictly for active state surfaces — native Hail apps (macOS, iOS, watchOS dark-only) where platform conventions apply, screencasts, and live status indicators.

## 3. Visual Grammar & Shape Distinction

- **Direction B & Brand tokens:** Dark variants sit on night tile `#15293d` (designed for Film Dark `#05090d` and Wall `#07111b`); Light variants use each face's soft tinted rounded-square tile from `manifest.json` with a crisp ink edge (`#10202e` / `#526214`) for `#fbfbf7` / `#f8f4e3` paper. App faces use Watt's green `#bccd8f` on dark and `#526214` on light.
- **IBM Plex Mono monospace font rule:** Every badge letter (`!`, `?`, `z`) specifies `font-family: "IBM Plex Mono", ui-monospace, Menlo, monospace; font-weight: 600;` per round 10 of `design/bot-icon-sets/README.md`, preventing serif fallback when rendered as an image.
- **Flat vector discipline:** Zero `<linearGradient>`, zero `<radialGradient>`, zero `<filter>`, zero `drop-shadow`, zero glow, zero confetti, zero cartoon bounce.
- **Shape distinction at every size (16 / 24 / 32 / 64 px):** The rounded-square tile (`x="56" y="56" width="912" height="912" rx="184"`) never scales, clips, or morphs in any animation frame, preserving unambiguous distinction from round `#f1e1b0` human sand-disc icons by shape alone.

## 4. Nine Canonical States & Motion Grammar

| # | Canonical Slug | Meaning | Timing | Visual Cue & Motion | Reduced-Motion Fallback |
|---|---|---|---|---|---|
| 1 | `rest` | Resting / ready | 5.2 s loop | Crisp ocular blink at 92.5% (`scaleY(0.14)` along each eye's own axis, including tilted Grok Bot pill eyes); steady tile and head. | Static open eyes, resting frame. |
| 2 | `wperson` | Waiting on a person (human boundary) | 2.4 s loop | Strictly `#ee92d4` (Direction B human-boundary pink) rounded-square corner badge with canonical `!` in IBM Plex Mono + rim opacity pulse + attentive `-14` SVG unit upward poise. | Static `#ee92d4` `!` badge and rim, attentive gaze. |
| 3 | `wbot` | Waiting on a bot | 2.8 s loop | Calm sideward glance toward peer bot (`+18` SVG units) + canonical `···` three-dot peer badge (`b-b`) with restrained left-to-right opacity wave. | Eyes shifted right, static `···` badge. |
| 4 | `waking` | Waking / coming online | 2.0 s loop | Alert widened eyes (`scale(1.16)`) + canonical three geometric wake rays (`.wk`) above the head in Pricke (`#bccd8f` dark / `#526214` light). | Static wake rays at 0.95 opacity, alert eyes. |
| 5 | `working` | Working / processing | 1.8 s loop | Focused narrowed eyes (`scaleY(0.72)`) with restrained horizontal scan (`±18` SVG units), subtle `-7` SVG unit cadence, and 3-tick geometric top step bar. | Narrowed eyes centered, static 3-tick bar. |
| 6 | `done` | Settled / complete | 0.55 s one-shot (`forwards`) | Calm settled eyes (`scaleY(0.62)`) + strictly `#4fd1a1` mint rounded-square corner badge with canonical `✓` checkmark draw-in and settled rim. | Fully drawn `✓` checkmark and settled mint rim. |
| 7 | `unknown` | Unknown / unverified | 3.2 s loop | Dimmed head (`opacity: 0.58`), dashed rounded-square tile border (`stroke-dasharray="44 28"`), and canonical dashed-rim `?` badge (`b-q`) in IBM Plex Mono with gentle opacity breath. | Static dimmed head, dashed tile border, static `?` badge. |
| 8 | `asleep` | Asleep / off-shift | 3.8 s loop | Closed flat eyes (`scaleY(0.14)`), dimmed head (`opacity: 0.78`) with slow calm breathing (`+10` SVG units), and canonical `z` / `z` badge (`b-z` + `.zz`) in IBM Plex Mono with staggered drift. | Closed eyes, dimmed head, static `z` badge. |
| 9 | `declined` | Declined / blocked / refused | 2.6 s cycle (0.36 s jolt + 2.24 s hold) | Narrowed eyes (`scaleY(0.46)`), crisp stepped horizontal micro-jolt (`±16` SVG units) followed by long calm hold, and steady `#d9534f` canonical `—` bar badge (`b-x`, zero strobe). | Zero jolt, steady `#d9534f` `—` badge and rim. |

## 5. File Layout & Usage

```
bot-face-animations/
├── svg/
│   ├── dark/<state>/<category>/<face>.svg    (279 SVGs: 31 faces × 9 states, night tile #15293d)
│   └── light/<state>/<category>/<face>.svg   (279 SVGs: 31 faces × 9 states, soft tinted tile)
├── animations-manifest.json
├── generate-animations.mjs
├── verification-sheet.html
├── verification-preview.png
├── AUDIT-AND-PROPOSAL.md
└── SHA256SUMS
```

Every SVG is self-contained (inline `<style>` with CSS `@keyframes` and `@media (prefers-reduced-motion: reduce)`) and works directly via `<img>`, `<object>`, WebViews, and native SVG renderers.

## 6. Attribution & Compliance

- **Go gopher:** Design by Renee French, licensed under CC BY 4.0 (preserved in `<desc>` and `<metadata>` of all 18 `go.svg` files).
- **Python:** Preserves brighter `#4B8BBE` on dark across all 9 states.
- **Handles only:** Roster IDs and handles only; no personal names. Ready for review and PR staging into `shoalmark/brand`.
