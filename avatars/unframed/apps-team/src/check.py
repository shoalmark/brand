#!/usr/bin/env python3
"""Checks the three faces, then plants faults and expects each to be caught.

    python3 -B check.py OUT WORK BRAND D46 D46D

Every check of D46 runs here with D46's limits, but for one: see "round disc".
Kit and Tessa equal D46 by sha256; Helm has the captains' outline and eyes, and
wears nothing. New: Helm equals D46d's candidate B, and the horizon is one: level,
edge to edge, clear of the eyes in all nine states, and on a whole pixel.

OUT and WORK as build.py left them. Needs Pillow and a Chrome (P2_CHROME).
"""
import hashlib, math, pathlib, re, sys, xml.etree.ElementTree as ET
from PIL import Image
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import build, faces
OUT, WORK, BRAND, D46, D46D = map(pathlib.Path, sys.argv[1:6]); HELM = 'apps.planner'; REST = [k for k in faces.HELMS if k != faces.CHOICE]; DOCK, PAPERS = '#0d1720', ('#fbfbf7', '#f8f4e3')
passed, failed = 0, []
def ok(c, what):
    global passed
    if c: passed += 1
    else: failed.append(what); print('FAULT', what)

rgb = lambda h: [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
lin = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
lum = lambda h: sum(k * lin(c) for k, c in zip((.2126, .7152, .0722), rgb(h)))
def con(a, b): a, b = sorted((lum(a), lum(b))); return (b + .05) / (a + .05)
CVD = {'all colours': None, 'red-green, deutan': ((.367322, .860646, -.227968), (.280085, .672501, .047413), (-.01182, .04294, .968881)),
       'red-green, protan': ((.152286, 1.052583, -.204868), (.114503, .786281, .099216), (-.003882, -.048116, 1.051998)), 'grey only': ((.2126, .7152, .0722),) * 3,
       'blue-yellow, tritan': ((1.255528, -.076749, -.178779), (-.078411, .930809, .147602), (.004733, .691367, .3039))}
def oklab(c, m):
    c = [lin(v / 255) for v in c]
    if m: c = [max(0, min(1, sum(a * b for a, b in zip(r, c)))) for r in m]
    r, g, b = c; l, m_, s = (max(0, v) ** (1 / 3) for v in (.4122214708 * r + .5363325363 * g + .0514459929 * b, .2119034982 * r + .6806995451 * g + .1073969566 * b, .0883024619 * r + .2817188376 * g + .6299787005 * b))
    return .2104542553 * l + .793617785 * m_ - .0040720468 * s, 1.9779984951 * l - 2.428592205 * m_ + .4505937099 * s, .0259040371 * l + .7827717662 * m_ - .808675766 * s

# ---- one SVG: every fault found in its text
ALLOWED = {c for d in (*faces.HELMS.values(), faces.KIT, faces.TESSA) for c in d.values()} | {faces.INK}
def eyes_of(root):
    o = {}
    for e in root.iter():
        if e.get('id', '').startswith('eye-'): o[e.get('id')] = tuple(float(e.get(k)) for k in ('x', 'y', 'width', 'height'))
    return o
_m = (BRAND / 'unframed/svg/seats/rust.planner.svg').read_text('utf-8'); _x, _y, _k = map(float, re.search(r'translate\(([-\d.]+) ([-\d.]+)\) scale\(([\d.]+)\)', _m).groups())
MIKE = {i: (v[0] * _k + _x, v[1] * _k + _y, v[2] * _k, v[3] * _k) for i, v in eyes_of(ET.fromstring(_m)).items()}   # read from the kit
def in_rr(px, py, x, y, w, h, r):
    dx, dy = max(x + r - px, px - (x + w - r), 0), max(y + r - py, py - (y + h - r), 0)
    return x <= px <= x + w and y <= py <= y + h and dx * dx + dy * dy <= r * r
EYES = {'rest': (1, 1, 0, 0), 'wperson': (1.06, 1.06, 0, -14), 'wbot': (1, 1, 18.9, 0), 'waking': (1.16, 1.16, 0, 0), 'working': (1, .72, 18, 0), 'done': (1, .62, 0, 0),
        'unknown': (1, .68, 0, 0), 'asleep': (1, .14, 0, 0), 'declined': (1, .46, 0, 0)}
def points(eye, state):
    x, y, w, h = eye; sx, sy, dx, dy = EYES[state]; cx, cy, r = x + w / 2, y + h / 2, w / 2
    for i in range(73):
        for j in range(97):
            u, v = -w / 2 + w * i / 72, -h / 2 + h * j / 96
            if in_rr(u, v, -w / 2, -h / 2, w, h, r): yield cx + u * sx + dx, cy + v * sy + dy
def roof(address, x):
    """The lowest line of whatever hangs over the eyes, at x."""
    if address == 'apps.builder': return 424 - .3204 * abs(x - 512)
    return 0
def horizon_faults(shapes, e):
    m = [re.search(r'd="M([\d.]+) ([\d.]+)C.* ([\d.]+) ([\d.]+)Z" fill="' + faces.HELMS['B']['low'], s) for s in shapes]; m = [x for x in m if x]
    if len(m) != 1: return ['no horizon']
    x1, y1, x0, y0 = map(float, m[0].groups()); f = []
    if y0 != y1: f.append('the horizon is not level')
    if y0 % 64: f.append('the horizon is off the pixel at 16 px')
    if x1 - x0 < .9 * 876: f.append('the horizon does not run edge to edge: a chin')
    low = max(y for st in EYES for s in e for x, y in points(e[s], st))
    if y0 - low < 64: f.append(f'the horizon is {y0 - low:.0f} units under the eyes: less than a pixel at 16 px')
    return f
def svg_faults(address, light, text, which=None):
    f = []; name = faces.FACES[address][0]
    try: root = ET.fromstring(text)
    except ET.ParseError as e: return [f'not well-formed: {e}']
    if root.get('viewBox') != '0 0 1024 1024' or root.get('width') != '1024' or root.get('height') != '1024': f.append('viewBox or size')
    ids = [e.get('id') for e in root.iter() if e.get('id')]
    if ids != ['head', 'eye-left', 'eye-right']: f.append(f'part ids {ids}')
    t = [e.text for e in root if e.tag.endswith('title')]
    if t != [f'{name} · {address}']: f.append('title')
    if not [e for e in root if e.tag.endswith('desc') and e.text]: f.append('desc')
    tags = {e.tag.split('}')[1] for e in root.iter()}
    if tags - {'svg', 'title', 'desc', 'g', 'path', 'rect', 'circle'}: f.append(f'elements {tags}')
    if re.search(r'gradient|filter|shadow|url\(|<style|<image|<text', text, re.I): f.append('gradient, glow, shadow or text')
    n = sum('stroke' in e.attrib for e in root.iter())
    if n != (1 if light else 0): f.append(f'{n} strokes')
    cols = set(re.findall(r'(?:fill|stroke)="(#[0-9a-fA-F]+)"', text))
    if cols - ALLOWED: f.append(f'colours {cols - ALLOWED}')
    if light and re.sub(r'\n    <g fill="none".*?</g>|\s*<desc>.*?</desc>', '', text) != re.sub(r'\s*<desc>.*?</desc>', '', faces.svg(address, False, which)): f.append('light is not the base plus its hairline')
    e = eyes_of(root)
    if address == HELM and len(e) == 2:      # a captain, and nothing worn
        art = re.sub(r'<g fill="none".*?</g>', '', text, flags=re.S); shapes = re.findall(r'<(?:path|circle|rect(?! id="eye))[^>]*>', art)
        if len(shapes) != 1 + ('low' in faces.HELMS[which or faces.CHOICE]): f.append(f'{len(shapes)} shapes in the head: something is worn')
        if any(abs(a - b) > .1 for s in e for a, b in zip(e[s], MIKE[s])): f.append("the eyes are not where Capt. Mike's are")
        if 'low' in faces.HELMS[which or faces.CHOICE]: f += horizon_faults(shapes, e)
    if len(e) == 2:
        for st in EYES:
            halo = (604, -12) if st == 'asleep' else (604, 604)
            for side in e:
                pts = list(points(e[side], st))
                if st not in ('rest', 'waking', 'working') and any(in_rr(x, y, *halo, 432, 432, 128) for x, y in pts): f.append(f'{st}: badge over {side}')
                if any(y < roof(address, x) + 6 for x, y in pts): f.append(f'{st}: {side} under the cap or lid')
                if address == 'apps.reviewer' and side == 'eye-left' and any(math.hypot(x - 384, y - 512) > 152 for x, y in pts): f.append(f'{st}: pupil leaves the glass')
        if abs(e['eye-left'][1] + e['eye-left'][3] / 2 - e['eye-right'][1] - e['eye-right'][3] / 2) > 8: f.append('eyes not level')
    return f

for a in faces.FACES:
    for light in (0, 1):
        t = (OUT / 'svg' / f'{a}{"-light" if light else ""}.svg').read_text('utf-8'); f = svg_faults(a, light, t); ok(not f, f'{a} light={light}: {f}')
for k in faces.HELMS:
    if k != faces.CHOICE:
        for light in (0, 1): f = svg_faults(HELM, light, (WORK / 'helm-others' / f'{HELM}-{k}{"-light" if light else ""}.svg').read_text('utf-8'), k); ok(not f, f'Helm {k} light={light}: {f}')
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def same(a, b): return a.is_file() and b.is_file() and sha(a) == sha(b)
kept = [p.relative_to(D46) for d in ('svg', 'png') for p in sorted((D46 / d).iterdir()) if not p.name.startswith(HELM)]
for s in ('', '-light'): ok(same(OUT / 'svg' / f'{HELM}{s}.svg', D46D / 'helm-others' / f'{HELM}-B{s}.svg'), f'Helm{s} is not the B that was shown')
ok(len(kept) == 24, f'{len(kept)} files of Kit and Tessa in D46')
for p in kept: ok(same(D46 / p, OUT / p), f'{p} differs from D46')
for a in ('apps.builder', 'apps.reviewer'):  # and the source here still draws D46's faces
    for light in (0, 1): ok(faces.svg(a, light) == (D46 / 'svg' / f'{a}{"-light" if light else ""}.svg').read_text('utf-8'), f'{a}: the source drifted from D46')
print(f'Kit and Tessa: {sum(same(D46 / p, OUT / p) for p in kept)} of {len(kept)} files equal D46 by sha256')
ok(sorted(p.name for p in (OUT / 'svg').iterdir()) == sorted(f'{a}{s}.svg' for a in faces.FACES for s in ('', '-light')), 'the names in svg/')

# ---- contrast
for a, c in (('Capt. Helm B', faces.HELM['face']), ('Kit left', faces.KIT['left']), ('Kit right', faces.KIT['right']), ('Tessa face', faces.TESSA['face'])):
    print(f'{a:16} {c}  eyes {con(c, faces.INK):.1f}:1   dock {con(c, DOCK):.1f}:1   paper {con(c, PAPERS[0]):.2f}:1 and {con(c, PAPERS[1]):.2f}:1')
    ok(con(c, faces.INK) >= 4.5, f'{a}: eyes'); ok(con(c, DOCK) >= 4.5, f'{a}: dock'); ok(con(c, PAPERS[0]) >= 1.68, f'{a}: paper, below the palest seat')
ok(con(faces.TESSA['glass'], faces.INK) >= 7, 'Tessa: pupil on glass')
c = faces.HELMS['B']; print(f'Helm horizon     {c["low"]}  against the face {con(c["low"], c["face"]):.2f}:1   dock {con(c["low"], DOCK):.1f}:1   paper {con(c["low"], PAPERS[0]):.2f}:1')
ok(con(c['low'], c['face']) >= 1.5, 'the two blues are too close'); ok(con(c['low'], DOCK) >= 3, 'the horizon sinks into the dock')
for k in REST:
    c = faces.HELMS[k]; print(f'not chosen: {k}    {c["face"]}  eyes {con(c["face"], c["eyes"]):.1f}:1   dock {con(c["face"], DOCK):.1f}:1   paper {con(c["face"], PAPERS[0]):.2f}:1' + (f'   horizon {c["low"]}, dock {con(c["low"], DOCK):.1f}:1' if 'low' in c else ''))

# ---- fill, centre, silhouette at full size
pg = WORK / 'full.html'; pg.write_text('<!doctype html><style>body{margin:0;width:3072px}img{display:block;float:left}</style>' + ''.join(f'<img src="{a}-dark.svg" width="1024" height="1024">' for a in faces.FACES), 'utf-8')
build.chrome(pg, WORK / 'full.png', 3072, 1200); full = Image.open(WORK / 'full.png').convert('RGBA')
def size(im):
    al = im.getchannel('A').point(lambda v: 255 if v > 127 else 0); x0, y0, x1, y1 = al.getbbox(); w, h = x1 - x0, y1 - y0
    px = al.resize((128, 128)).load(); r = max(w, h) / 16
    disc = {(x, y) for x in range(128) for y in range(128) if math.hypot(x + .5 - (x0 + x1) / 16, y + .5 - (y0 + y1) / 16) <= r}; ink = {(x, y) for x in range(128) for y in range(128) if px[x, y] > 127}
    return max(w, h) / 10.24, (x0 + x1) / 2, (y0 + y1) / 2, len(ink & disc) / len(ink | disc)
(WORK / 'lopsided.svg').write_text(faces.svg(HELM).replace('950 204 950 512S', '950 382 950 512S'), 'utf-8')   # a fault that once stood here
pg = WORK / 'mike.html'; pg.write_text('<!doctype html><style>body{margin:0;width:3072px}img{display:block;float:left}</style>' + ''.join(f'<img src="{x}.svg" width="1024" height="1024">' for x in ('rust.planner-dark', 'tool.planner-dark', 'lopsided')), 'utf-8')
build.chrome(pg, WORK / 'mike.png', 3072, 1200); mk = Image.open(WORK / 'mike.png').convert('RGBA'); mike, pype, lop = (mk.crop((1024 * i, 0, 1024 * i + 1024, 1024)) for i in range(3))
# Round disc: D46 set the limit at 92 %. That was too tight for a captain: Capt. Mike and Capt. Pype are above it. Helm may be no rounder than they are.
print(f'D46 allowed 92 % shared with a round disc; Capt. Mike shares {100 * size(mike)[3]:.1f} %, Capt. Pype {100 * size(pype)[3]:.1f} %')
for i, a in enumerate(faces.FACES):
    fill, cx, cy, iou = size(full.crop((1024 * i, 0, 1024 * i + 1024, 1024))); limit = size(mike)[3] + .005 if a == HELM else .92
    print(f'{a:16} fills {fill:.1f} %, centre ({cx:.0f}, {cy:.0f}), shares {100 * iou:.1f} % with a round disc')
    ok(85.2 <= fill <= 90.2, f'{a}: fill'); ok(abs(cx - 512) <= 3 and abs(cy - 512) <= 3, f'{a}: centre'); ok(iou < limit, f'{a}: near a round disc')
def mask(im): return im.getchannel('A').point(lambda v: 255 if v > 127 else 0).resize((256, 256))
def share(p, q): p, q = p.tobytes(), q.tobytes(); return sum(a > 127 and b > 127 for a, b in zip(p, q)) / sum(a > 127 or b > 127 for a, b in zip(p, q))
def captain(im): m = mask(im); return share(m, m.transpose(Image.Transpose.FLIP_LEFT_RIGHT)), share(m, m.transpose(Image.Transpose.FLIP_TOP_BOTTOM)), share(m, mask(mike))
true = lambda v: v[0] > .995 and v[1] > .995 and v[2] > .98
v = captain(full.crop((0, 0, 1024, 1024))); print(f"Helm's outline: {100 * v[0]:.1f} % even left to right, {100 * v[1]:.1f} % top to bottom, {100 * v[2]:.1f} % shared with Capt. Mike's"); ok(true(v), "Helm's outline is not the captains'")

# ---- the 30 PNGs
want = {f'{a}{s}-{z}.png' for a in faces.FACES for s in ('', '-light') for z in build.SIZES}
ok({p.name for p in (OUT / 'png').iterdir()} == want, 'the names in png/')
for nme in sorted(want):
    im = Image.open(OUT / 'png' / nme); z = int(nme.rsplit('-', 1)[1][:-4]); ok(im.size == (z, z) and im.mode == 'RGBA', f'{nme}: size or mode')
    ok(all(im.getpixel(p)[3] == 0 for p in ((0, 0), (z - 1, 0), (0, z - 1), (z - 1, z - 1))), f'{nme}: corners not empty'); ok(im.getchannel('A').getextrema()[1] == 255, f'{nme}: nothing drawn')

# ---- every picture a page names can be opened (a broken one once stood on the light sheet)
def opens(p):
    try: ET.parse(p) if p.suffix == '.svg' else Image.open(p).load(); return True
    except Exception: return False
import urllib.parse
for page in ('plain', 'sheet-dark', 'sheet-light', 'helm-B'):
    for src in sorted(set(re.findall(r'<img[^>]*src="([^"]+)"', (WORK / f'{page}.html').read_text('utf-8')))):
        p = pathlib.Path(urllib.parse.unquote(src[7:])) if src.startswith('file://') else WORK / src; ok(opens(p), f'{page}: {p.name} does not open')

# ---- told apart at 16 px: the mean colour distance over the tile, against all 31 faces of the kit
kit = sorted(f.stem for d in ('apps', 'ecosystem', 'seats') for f in (BRAND / 'unframed/svg' / d).glob('*.svg')); ok(len(kit) == 31, f'{len(kit)} faces in the kit')
def grid(a, light, m):
    s = '-light' if light else ''; im = Image.open((OUT / 'png' if a in faces.FACES else WORK) / f'{a}{s}-16.png'); bg = Image.new('RGBA', im.size, PAPERS[0] if light else DOCK); bg.alpha_composite(im)
    b = bg.tobytes(); return [oklab(b[i:i + 3], m) for i in range(0, len(b), 4)]
dist = lambda p, q: 100 * sum(math.dist(a, b) for a, b in zip(p, q)) / 256
for light in (0, 1):
    for view, m in CVD.items():
        g = {a: grid(a, light, m) for a in [*faces.FACES, *kit]}; other = {k: grid(f'helm-{k}', light, m) for k in REST}
        old = min((dist(g[a], g[b]), a, b) for i, a in enumerate(kit) for b in kit[i + 1:])
        line = []
        for a in faces.FACES:
            d, b = min((dist(g[a], g[b]), b) for b in g if b != a); line.append(f'{faces.FACES[a][0]} {d:.1f} ({b})'); ok(d > old[0] * 1.5, f'{a}: too near {b} at 16 px, {view}')
        line.append('not chosen: ' + ', '.join('%s %.1f (%s)' % ((k,) + min((dist(other[k], g[b]), b) for b in g if b != HELM)) for k in REST))
        print(f'16 px, {"paper" if light else "dock "}, {view:19} nearest: ' + ', '.join(line) + f'; nearest pair already in the kit {old[0]:.1f} ({old[1]}, {old[2]})')

# ---- planted faults
base = {a: faces.svg(a) for a in faces.FACES}; H, K, T = faces.FACES
plants = [(H, 'id="eye-left"', 'id="eyeleft"'), (H, '#5b8ff0', '#ee92d4'), (H, 'M926.8 704', 'M926.8 672'), (H, '704', '640'), (H, '704', '690'), (H, 'M926.8 704', 'M800 704'), (H, '#2f61c9', '#5b8ff0'), (H, '<rect id="eye-right"', '<rect stroke="#10202e" id="eye-right"'), (H, 'viewBox="0 0 1024 1024"', 'viewBox="0 0 1000 1000"'),
          (H, 'x="593.6" y="416.8"', 'x="593.6" y="458"'), (H, 'y="416.8"', 'y="400"'), (H, '</g>', '<path d="M96 256H928V320H96Z" fill="#10202e"/></g>'), (K, 'y="440"', 'y="460"'), (K, 'y="440"', 'y="404"'), (K, 'Kit ·', 'Kit -'), (K, '</g>', ''), (K, '<path d="M512 348', '<path id="lid" d="M512 348'),
          (T, 'x="318" y="414" width="132"', 'x="238" y="414" width="292"'), (T, 'x="640" y="432"', 'x="640" y="482"'), (T, '<circle', '<ellipse'), (T, 'fill="#2797b5"', 'fill="url(#g)"')]
caught = 0
for a, old_, new in plants:
    assert old_ in base[a], (a, old_); hit = svg_faults(a, 0, base[a].replace(old_, new)); caught += bool(hit); ok(hit, f'planted fault not caught: {a} {new}')
l = faces.svg(H, True).replace('#5b8ff0', '#4a84ee', 1); hit = svg_faults(H, 1, l); ok(hit, 'planted fault not caught: light art changed'); caught += bool(hit)
hit = not true(captain(lop)); ok(hit, 'planted fault not caught: lopsided outline'); caught += hit
near = WORK / 'near.svg'; near.write_bytes((D46 / 'svg/apps.builder.svg').read_bytes().replace(b'#ee8a45', b'#ee8a46')); hit = not same(near, D46 / 'svg/apps.builder.svg'); ok(hit, 'planted fault not caught: one digit of Kit changed'); caught += hit
bad = WORK / 'broken.svg'; bad.write_text('<svg xmlns="http://www.w3.org/2000/svg"><g></svg>'); ok(not opens(bad), 'planted fault not caught: broken picture'); caught += 1
print(f'planted faults caught: {caught} of {len(plants) + 4}'); print(f'{passed} checks passed, {len(failed)} failed'); sys.exit(bool(failed))
