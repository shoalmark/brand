#!/usr/bin/env python3
"""Builds svg/, png/, the two sheets, the stills of the nine states and helm-B.png.

    python3 -B build.py OUT WORK BRAND FONTS D46

Only Capt. Helm is drawn into svg/ and png/. Kit's and Tessa's files are copied from
D46, the folder of the approved faces, byte for byte.

OUT gets the pictures, WORK the pages they are photographed from. BRAND is the
brand kit's avatars folder (read only), FONTS holds Inter (sans.ttf) and IBM Plex
Mono (mono-600.woff2). Needs Pillow and a Chrome, named by P2_CHROME.
"""
import copy, html, os, pathlib, re, shutil, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import faces

SIZES = (16, 24, 32, 48, 64)
NEW = 'apps.planner'
THEMES = {'dark': dict(bg='#0d1720', ink='#e6edf3', soft='#9bb0c2', line='#2a3f55', cue='#bccd8f'),
          'light': dict(bg='#fbfbf7', ink='#10202e', soft='#4c5d6c', line='#cfd3cc', cue='#526214')}
ROWS = [('Captains', 'apps.planner', ['rust.planner', 'tool.planner', 'brand-comms.planner']),
        ('Builders', 'apps.builder', ['rust.builder', 'tool.builder']),
        ('Reviewers and seers', 'apps.reviewer', ['rust.reviewer', 'tool.reviewer', 'org.reviewer', 'brand-comms.reviewer', 'audit.auditor', 'org.coordinator', 'org.designer'])]
STATES = [('rest', 'at rest'), ('wperson', 'waits for a person'), ('wbot', 'waits for a bot'), ('waking', 'waking'), ('working', 'working'),
          ('done', 'done'), ('unknown', 'not known'), ('asleep', 'asleep'), ('declined', 'declined')]
SEATS = [s for _, _, r in ROWS for s in r]

def chrome(page, png, w, h):
    exe = os.environ.get('P2_CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        subprocess.run([exe, '--headless', '--disable-gpu', '--hide-scrollbars', '--force-color-profile=srgb', '--force-device-scale-factor=1',
                        '--allow-file-access-from-files', '--default-background-color=00000000', f'--user-data-dir={prof}', f'--window-size={w},{h}',
                        f'--screenshot={png}', pathlib.Path(page).resolve().as_uri()], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)

def hairline(svg):
    """The spec's light rule for a seat: the 1 px ink hairline round its head, under the fills."""
    ET.register_namespace('', 'http://www.w3.org/2000/svg'); root = ET.fromstring(svg)
    parent, i, head = next((p, i, c) for p in root.iter() for i, c in enumerate(p) if c.get('id') == 'head')
    back = copy.deepcopy(head)
    for e in back.iter():
        for k in ('id', 'fill'): e.attrib.pop(k, None)
        if not e.tag.endswith('}g'): e.set('vector-effect', 'non-scaling-stroke')
    g = ET.Element('{http://www.w3.org/2000/svg}g', {'fill': 'none', 'stroke': faces.INK, 'stroke-width': '2', 'opacity': '.2'}); g.append(back)
    parent.insert(i, g); return ET.tostring(root, 'unicode')

def still(address, state, th):
    """One steady frame of a state: the spec's badge and cue, the eyes as STATES.md lists them."""
    t = THEMES[th]; light = th == 'light'; s = faces.svg(address, light)
    sx, sy, dx, dy, dim = {'rest': (1, 1, 0, 0, 1), 'wperson': (1.06, 1.06, 0, -14, 1), 'wbot': (1, 1, 18.9, 0, 1), 'waking': (1.16, 1.16, 0, 0, 1), 'working': (1, .72, 18, 0, 1),
                           'done': (1, .62, 0, 0, 1), 'unknown': (1, .68, 0, 0, .58), 'asleep': (1, .14, 0, 0, 1), 'declined': (1, .46, 0, 0, 1)}[state]
    def eye(m):
        x, y, w, h = (float(re.search(rf' {k}="([\d.]+)"', m[0])[1]) for k in ('x', 'y', 'width', 'height')); cx, cy = x + w / 2, y + h / 2
        return m[0].replace('/>', f' transform="translate({cx + dx} {cy + dy}) scale({sx} {sy}) translate({-cx} {-cy})" opacity="{dim}"/>')
    s = re.sub(r'<rect id="eye-[^>]*/>', eye, s).replace('<g id="head">', f'<g id="head" opacity="{dim * (.78 if state == "asleep" else 1)}">')
    badge = {'wperson': ('#ee92d4', '#10202e', '!'), 'done': ('#4fd1a1', '#10202e', ''), 'declined': ('#d9534f', '#fbfbf7', ''),
             'wbot': ('#eef2f5', '#10202e', '') if light else ('#15293d', '#d9e4ec', ''), 'unknown': ('#fbfbf7', '#10202e', '?') if light else ('#0d1720', '#d9e4ec', '?'),
             'asleep': ('#eef2f5', '#10202e', 'z') if light else ('#15293d', '#9bb0c2', 'z')}.get(state)
    o = ''
    if badge:
        fill, ink, ch = badge; y = 32 if state == 'asleep' else 648
        edge = f' stroke="{faces.INK}" stroke-width="1" vector-effect="non-scaling-stroke"' if light and state in ('wbot', 'asleep') else ''
        o = f'<rect x="604" y="{y - 44}" width="432" height="432" rx="128" fill="{t["bg"]}"/><rect x="648" y="{y}" width="344" height="344" rx="96" fill="{fill}"{edge}/>'
        if ch: o += f'<text x="820" y="{y + 172 + 78}" text-anchor="middle" font-family="Mono" font-weight="600" font-size="224" fill="{ink}">{ch}</text>'
        if state == 'unknown': o += f'<rect x="660" y="660" width="320" height="320" rx="84" fill="none" stroke="{"#10202e" if light else "#8d9aa6"}" stroke-width="24" stroke-dasharray="44 28"/>'
        if state == 'wbot': o += ''.join(f'<circle cx="{x}" cy="820" r="28" fill="{ink}" opacity="{a}"/>' for x, a in ((744, 1), (820, .65), (896, .3)))
        if state == 'done': o += f'<path d="M744 824L796 876L898 764" fill="none" stroke="{ink}" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>'
        if state == 'declined': o += f'<rect x="736" y="800" width="168" height="40" rx="20" fill="{ink}"/>'
    if state == 'waking': o = f'<path d="M512-128V-28M356-98L404-14M668-98L620-14" fill="none" stroke="{t["cue"]}" stroke-width="32" stroke-linecap="round"/>'
    if state == 'working': o = ''.join(f'<rect x="{x}" y="-96" width="88" height="40" rx="20" fill="{t["cue"]}" opacity="{a}"/>' for x, a in ((348, 1), (468, .25 if light else .28), (588, .25 if light else .28)))
    return re.sub(r'\s*<(title|desc)>.*?</\1>', '', s).replace('</svg>', o + '</svg>').replace('<svg ', '<svg overflow="visible" ', 1)

def tile(address, th):
    """The kit's framed form: the face at 0.588 of its size on the seats' rounded-square tile."""
    main = {'apps.planner': faces.HELM['face'], 'apps.builder': faces.KIT['left'], 'apps.reviewer': faces.TESSA['face']}[address]
    inner = re.sub(r'^<svg[^>]*>|</svg>\s*$|\s*<(title|desc)>.*?</\1>', '', faces.svg(address))
    return f'<svg viewBox="44 44 936 936"><rect x="56" y="56" width="912" height="912" rx="184" fill="#15293d" stroke="{main}" stroke-width="24" stroke-opacity=".58"/><g transform="translate(210.8 210.8) scale(.5882)">{inner}</g></svg>'

def main():
    out, work, brand, fonts, d46 = map(pathlib.Path, sys.argv[1:6]); seats = brand / 'unframed/svg/seats'
    for d in (out / 'svg', out / 'png', work): d.mkdir(parents=True, exist_ok=True)
    art, name = {}, {a: f[0] for a, f in faces.FACES.items()}
    for a in faces.FACES:
        for th in THEMES:
            f = f'{a}{"-light" if th == "light" else ""}.svg'
            if a == NEW: (out / 'svg' / f).write_text(faces.svg(a, th == 'light'), 'utf-8')
            else: shutil.copyfile(d46 / 'svg' / f, out / 'svg' / f)
            art[a, th] = (out / 'svg' / f).read_text('utf-8')
    for th in THEMES:                        # Helm's candidates, and D46's Helm to compare with
        suf = '-light' if th == 'light' else ''; art['helm-D46', th] = (d46 / 'svg' / f'{NEW}{suf}.svg').read_text('utf-8')
        for k in faces.HELMS:
            art[f'helm-{k}', th] = faces.svg(NEW, th == 'light', k)
            if k != faces.CHOICE: (work / 'helm-others').mkdir(exist_ok=True); (work / 'helm-others' / f'{NEW}-{k}{suf}.svg').write_text(art[f'helm-{k}', th], 'utf-8')
    for s in SEATS:
        raw = (seats / f'{s}.svg').read_text('utf-8'); art[s, 'dark'], art[s, 'light'] = raw, hairline(raw)
        nm = re.search(r'<title>([^<]*)', raw)[1].split(' · '); name[s] = nm[0] if len(nm) == 2 else ''
    rest = [f for d in ('apps', 'ecosystem', 'seats') for f in sorted((brand / 'unframed/svg' / d).glob('*.svg')) if f.stem not in SEATS]
    for f in rest:  # not on the sheets; photographed for the comparison at 16 px (the seven app faces take the spec's green on paper)
        raw = f.read_text('utf-8'); art[f.stem, 'dark'] = raw
        art[f.stem, 'light'] = raw.replace('#10202e', '#fbfbf7').replace('#bccd8f', '#526214') if f.parent.name == 'apps' else hairline(raw)
    for (a, th), s in art.items(): (work / f'{a}-{th}.svg').write_text(s, 'utf-8')
    # 1. every face at every size, on nothing, in one photograph
    who = [*faces.FACES, *SEATS, *(f.stem for f in rest), 'helm-D46', *(f'helm-{k}' for k in faces.HELMS)]; spots = []; y = 0
    for th in THEMES:
        for a in who:
            x = 0
            for z in SIZES: spots.append((a, th, z, x, y)); x += 72
            y += 72
    (work / 'plain.html').write_text('<!doctype html><meta charset="utf-8"><style>body{margin:0}img{position:absolute}</style>' + ''.join(
        f'<img src="{a}-{th}.svg" width="{z}" height="{z}" style="left:{x}px;top:{y}px">' for a, th, z, x, y in spots), 'utf-8')
    chrome(work / 'plain.html', work / 'plain.png', 360, y); im = Image.open(work / 'plain.png').convert('RGBA')
    for a, th, z, x, y in spots:
        cut = im.crop((x, y, x + z, y + z)); suffix = '-light' if th == 'light' else ''
        cut.save((out / 'png' if a == NEW else work) / f'{a}{suffix}-{z}.png', optimize=True)
    for a in faces.FACES:
        if a != NEW:
            for f in sorted((d46 / 'png').glob(f'{a}-*.png')): shutil.copyfile(f, out / 'png' / f.name)
    # 2. the sheets and the stills
    face = lambda p: (fonts / p).resolve().as_uri()
    css = lambda t: (f'<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:Inter;src:url({face("sans.ttf")});font-weight:100 900}}@font-face{{font-family:Mono;src:url({face("mono-600.woff2")});font-weight:600}}'
        f'*{{box-sizing:border-box}}body{{margin:0;padding:44px 48px 40px;width:1600px;background:{t["bg"]};color:{t["ink"]};font:400 15px/1.4 Inter}}h1{{font:650 27px/1.2 Inter;letter-spacing:-.012em;margin:0 0 6px}}'
        f'.lead{{color:{t["soft"]};margin:0 0 30px;font-size:16px}}h2{{font:600 15px/1.2 Inter;margin:0 0 18px}}.cells{{display:flex}}.cell{{width:188px}}.pics{{display:flex;align-items:flex-end;gap:13px;height:64px}}'
        f'.nm{{font-weight:600;margin-top:12px;height:21px}}.ad{{font:600 11.5px/1.4 Mono;color:{t["soft"]}}}.new{{border-right:1px solid {t["line"]};margin-right:28px;width:172px}}'
        f'section{{border-top:1px solid {t["line"]};padding:20px 0 28px}}.pair{{display:grid;grid-template-columns:800px 1fr;column-gap:48px}}.px{{image-rendering:pixelated;display:block}}'
        f'.strip{{display:flex;gap:21px}}.strip div{{width:80px}}.strip .ad{{font-size:10px;margin-top:9px;line-height:1.3;overflow-wrap:anywhere}}.tiles{{display:flex;align-items:flex-end;gap:14px}}.tiles svg{{display:block}}svg text{{letter-spacing:0}}</style>')
    jobs, panels = [], []
    for th, t in THEMES.items():
        suf = '-light' if th == 'light' else ''
        def cell(a, new=False):
            return (f'<div class="cell{" new" if new else ""}"><div class="pics">' + ''.join(f'<img src="{a}-{th}.svg" width="{z}" height="{z}">' for z in (64, 32, 16))
                    + f'</div><div class="nm">{html.escape(name[a])}</div><div class="ad">{a}</div></div>')
        def row(r): return f'<section><h2>{r[0]}</h2><div class="cells">{cell(r[1], True)}{"".join(map(cell, r[2]))}</div></section>'
        def big(a): return (out / 'png' if a in faces.FACES else work) / f'{a}{suf}-16.png'
        tiles = ''.join(re.sub('<svg ', f'<svg width="{z}" height="{z}" ', tile(a, th), count=1).replace('<svg ', f'<svg style="margin-right:{44 if z == 16 else 0}px" ', 1) for a in faces.FACES for z in (96, 64, 32, 16))
        order = [x for r in ROWS for x in (r[1], *r[2])]
        strip = ''.join(f'<div><img class="px" width="80" height="80" src="{big(a).resolve().as_uri()}"><div class="ad">{html.escape(name[a]) or a}</div></div>' for a in order)
        page = (css(t) + f'<h1>Three faces for the apps team</h1><p class="lead">Each new face stands first in its row, beside the seats it must differ from, at 64, 32 and 16 px.</p>'
                f'<div class="pair">{row(ROWS[0])}{row(ROWS[1])}</div>'
                f'{row(ROWS[2])}<section><h2>The same faces at 16 px, each pixel enlarged 5 times</h2><div class="strip">{strip}</div></section>'
                f'<section style="padding-bottom:0"><h2>On the seats’ rounded-square tile, at 96, 64, 32 and 16 px</h2><div class="tiles">{tiles}</div></section>')
        (work / f'sheet-{th}.html').write_text(page, 'utf-8')
        jobs.append((f'sheet-{th}', th))
        # helm-B.png: Helm beside the three captains, one panel for each ground
        def pick(a): return (f'<div class="cell" style="width:200px"><div class="pics">' + ''.join(f'<img src="{a}-{th}.svg" width="{z}" height="{z}">' for z in (64, 32, 16)) + f'</div><div class="nm">{name[a]}</div><div class="ad">{a}</div></div>')
        def zoom(a): return f'<img class="px" width="128" height="128" src="{big(a).resolve().as_uri()}">'
        four = [NEW, *ROWS[0][2]]
        panels.append(f'<div style="background:{t["bg"]};color:{t["ink"]};padding:36px 48px 40px"><div style="display:grid;grid-template-columns:840px 1fr;align-items:start"><div><h2>{"Dark dock" if th == "dark" else "Paper"}, at 64, 32 and 16 px</h2><div class="cells">' + ''.join(map(pick, four))
                      + '</div></div><div><h2>16 px, each pixel enlarged 8 times</h2><div style="display:flex;gap:32px">' + ''.join(map(zoom, four)) + '</div></div></div></div>')
        head = ''.join(f'<div><div class="ad" style="color:{t["ink"]}">{c}</div><div style="font-size:13px;color:{t["soft"]}">{p}</div></div>' for c, p in STATES)
        def st(a): return ''.join(f'<div style="display:flex;align-items:flex-end;gap:12px">' + ''.join(still(a, s, th).replace('width="1024" height="1024"', f'width="{z}" height="{z}"') for z in (96, 32)) + '</div>' for s, _ in STATES)
        grid = 'display:grid;grid-template-columns:repeat(9,1fr);column-gap:10px'
        (work / f'states-{th}.html').write_text(css(t) + '<h1>The nine states as stills</h1><p class="lead">One steady frame of each state, at 96 and 32 px, by the unframed spec. Nothing here moves; the motion is a later turn.</p>'
            f'<div style="{grid};margin-bottom:34px">{head}</div>' + ''.join(f'<section style="padding:34px 0 26px"><div style="{grid}">{st(a)}</div><div class="nm">{name[a]}</div></section>' for a in faces.FACES), 'utf-8')
        jobs.append((f'states-{th}', th))
    t = THEMES['dark']
    (work / 'helm-B.html').write_text(css(t) + '<body style="padding:44px 0 0"><div style="padding:0 48px 8px"><h1>Capt. Helm, a level horizon</h1><p class="lead" style="margin:0">Beside the three captains, on the dark dock and on paper.</p></div>' + ''.join(panels).replace('class="ad"', 'class="ad" style="color:inherit;opacity:.72"'), 'utf-8')
    def shoot(j):
        chrome(work / f'{j[0]}.html', work / f'{j[0]}.png', 1600, 1500); im = Image.open(work / f'{j[0]}.png').convert('RGB')
        end = ImageChops.difference(im, Image.new('RGB', im.size, THEMES[j[1]]['bg'])).getbbox()[3]   # the last row with anything on it
        assert end < 1450, 'the page is taller than its photograph'
        im.crop((0, 0, 1600, end + 44)).save(out / f'{j[0]}.png', optimize=True)
    def plain(): chrome(work / 'helm-B.html', work / 'helm-B.png', 1600, 900); im = Image.open(work / 'helm-B.png').convert('RGB'); y = next(y for y in range(im.height - 1, 0, -1) if im.getpixel((4, y)) == (251, 251, 247)); im.crop((0, 0, 1600, y + 1)).save(out / 'helm-B.png', optimize=True)
    with ThreadPoolExecutor(4) as ex: last = ex.submit(plain); list(ex.map(shoot, jobs)); last.result()

if __name__ == '__main__': main()
