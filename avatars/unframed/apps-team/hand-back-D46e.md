# D46e: Capt. Helm with the level horizon

**The set now has Capt. Helm as B, exactly the drawing you saw.** Kit and Tessa are exactly as you approved them. The three faces are ready for your final look.

Open `helm-B.png` first, then `sheet-dark.png` and `sheet-light.png`.

## Does it read as a horizon?

Yes, at 16, 32 and 64 px, on dark and on paper, so I changed nothing in the drawing. I first tried the small touches that might have helped, and each made it worse:

- **Line higher:** it meets the eyes, and the lower part becomes a mask.
- **Line lower:** the band gets thin and becomes a chin.
- **Deeper blue below:** it looks like a beard, and it sinks into the dark dock.
- **Softer blue below:** the line fades at 16 px.

It reads as a horizon for three reasons: the line is level and runs from edge to edge, it stays at least one clear pixel under the eyes at 16 px, and it falls exactly between two pixels, so it is sharp. At 24 px it falls half way through a pixel, so one row is a blend; the line still shows.

In D46d I wrote that B "can read as a chin". Having tried it at every size, I take that back.

## What I changed beyond the one letter

- **The drawing: nothing.** Both of Helm's SVGs equal D46d's candidate B by sha256.
- **`build.py`** now makes `helm-B.png` in place of the two choice sheets.
- **`check.py`** has new checks for the horizon.
- **`STATES.md`** says what the horizon does in each of the nine states.

**The horizon has no part id of its own.** The spec allows exactly three ids, and a layer inside the head belongs to `head`, as Capt. Kern's dark inner square does. To change that, the spec has to change first; then it is one word in `src/faces.py`.

## Helm's measures

These are mean colour differences over the whole 16 px picture; higher is further apart.

| At 16 px | Nearest face on dark | Nearest face on paper |
|---|---|---|
| Full colour | 9.9 (Bob) | 10.4 (Bob) |
| Red-green blindness, two kinds | 10.3 and 9.1 (Oracle) | 11.0 and 8.7 (Oracle) |
| Blue-yellow blindness | 7.8 (Capt. Pype) | 8.6 (Capt. Pype) |
| Grey only | 4.6 (Capt. Mike) | 5.3 (Capt. Mike) |

- For comparison, in full colour Kit stands at 9.6 on dark and 7.4 on paper, and Tessa at 8.2 and 8.1.
- In every view Helm is at least 3 times as far from the nearest face as the two closest faces already in the kit are from each other.

| Contrast | Against the eyes | On the dark dock | On paper |
|---|---|---|---|
| The face, `#5b8ff0` | 5.2 : 1 | 5.7 : 1 | 3.1 : 1 |
| The part below the horizon, `#2f61c9` | no eyes there | 3.2 : 1 | 5.5 : 1 |

The two blues stand at 1.8 : 1 against each other. That is a quiet line, on purpose. It is weakest in `unknown`, where the whole face is faded.

## Kit and Tessa

All 24 files, 4 SVGs and 20 PNGs, equal D46's by sha256.

| File | sha256 begins |
|---|---|
| `svg/apps.builder.svg` | `3da733d77d3ac999` |
| `svg/apps.builder-light.svg` | `0779251a628b46b3` |
| `svg/apps.reviewer.svg` | `bec0b78fecb28845` |
| `svg/apps.reviewer-light.svg` | `b5a6fe9fefd5329b` |

## Checked

- 366 checks passed, none failed. 25 planted faults, all caught, five of them against the horizon: tilted, raised, off the pixel, too short, and in the wrong blue.
- Every D46d check still runs. The count was 373 there; it is lower because the two choice sheets, and the pictures they named, are gone.
- As in D46d, Helm is held to Capt. Mike's roundness and not to D46's 92 %, which no captain with that square can meet.
- Two builds into two folders gave the same bytes.
- I looked at `helm-B.png`, both sheets and both state pictures at 100 %, and at Helm's ten PNGs and eight of the nine states enlarged, on dark and on paper.

## Not checked

- The faces in the real dock, or drawn by the Mac's own SVG code. I used one browser only.
- Whether people see a horizon. That is my own eye, and yours.
- No commit, no push, no motion, nothing sent.

## For Hue

In `wbot`, at the full glance, Helm's right eye just touches the badge's clear edge, by 0.1 of a unit in 1024, as on Capt. Mike and Capt. Pype. This is unchanged from D46d.

## Files

- `helm-B.png`
- `svg/` (6), `png/` (30)
- `sheet-dark.png`, `sheet-light.png`, `states-dark.png`, `states-light.png`
- `STATES.md`, `src/` (`faces.py`, `build.py`, `check.py`)
- `SHA256SUMS`: every file but itself. To check, from this folder: `shasum -a 256 -c SHA256SUMS`

The word's sum matched (`5f1d9e90…`). Entries: version 16. Harness: the first vendor's, version 2.1.357, as the launch's log says.

**READY**
