#!/usr/bin/env python3
"""Draws the three faces of the apps team: apps.planner, apps.builder, apps.reviewer.

    python3 -B faces.py OUT      writes OUT/<address>.svg and OUT/<address>-light.svg

Kit and Tessa are D46's, line for line. Capt. Helm is new, in three candidates;
CHOICE says which one is the face. To take another, change that one letter.

Standard library only; the same input gives the same bytes. Every number is in
the 1024 x 1024 viewBox of the unframed seats; 64 units are one pixel at 16 px,
so the edges that carry a face at 16 px sit on multiples of 64.
"""
import math, pathlib, sys

INK, LIGHT = '#10202e', '#fbfbf7'            # the seats' eye ink; the light eyes of the kit's app faces on paper
CHOICE = 'B'
HELMS = {'A': dict(face='#4a84ee', eyes=INK),
         'B': dict(face='#5b8ff0', eyes=INK, low='#2f61c9'),
         'C': dict(face='#3a6fd7', eyes=LIGHT)}
HELM = HELMS[CHOICE]
KIT = dict(top='#ffd4ab', rim_l='#f9ac6e', rim_r='#ec8c4a', left='#ee8a45', right='#d4702b')
TESSA = dict(face='#2797b5', rim='#a6dbe8', glass='#f1fafc')

def n(v):
    s = f'{v:.1f}'
    return s[:-2] if s.endswith('.0') else s
def P(*pts): return ' '.join(f'{n(x)} {n(y)}' for x, y in pts)
def mix(a, b, t): return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
def corner(a, v, b, r):
    """Round the vertex v between a and b: (start, control, end) of a quadratic."""
    return mix(v, a, r / math.dist(v, a)), v, mix(v, b, r / math.dist(v, b))
def split(q, t):
    a, c, b = q; p, s = mix(a, c, t), mix(c, b, t); m = mix(p, s, t)
    return (a, p, m), (m, s, b)
def pill(id_, x, y, w, h, fill=INK):
    return f'<rect id="{id_}" x="{n(x)}" y="{n(y)}" width="{n(w)}" height="{n(h)}" rx="{n(min(w, h) / 2)}" fill="{fill}"/>'
def path(d, fill): return f'<path d="{d}" fill="{fill}"/>'

def helm(which=None):
    """The captains' soft square and the captains' eyes, where Capt. Mike and Capt. Pype have them."""
    c = HELMS[which or CHOICE]; r, k, j = 438, 308, 130      # their curve, 25.6 units wide in the kit, at 34.2
    lo, hi = 512 - r, 512 + r
    square = f'M512 {lo}C{512 + k} {lo} {hi} {lo + j} {hi} 512S{512 + k} {hi} 512 {hi} {lo} {512 + k} {lo} 512 {512 - k} {lo} 512 {lo}Z'
    head = [path(square, c['face'])]
    if 'low' in c:                                           # the horizon: the square below y = 704, eleven pixels down at 16 px
        q = ((hi, 512), (hi, 512 + k), (512 + k, hi), (512, hi)); a, b = 0, 1
        def cut(t):
            p, s, u = mix(q[0], q[1], t), mix(q[1], q[2], t), mix(q[2], q[3], t); v, w = mix(p, s, t), mix(s, u, t); return mix(v, w, t), w, u
        for _ in range(60):
            t = (a + b) / 2
            if cut(t)[0][1] < 704: a = t
            else: b = t
        s0, c1, c2 = cut(a); m = lambda p: (1024 - p[0], p[1])
        head.append(path(f'M{P(s0)}C{P(c1, c2, q[3])}C{P(m(c2), m(c1), m(s0))}Z', c['low']))
    return head, [square], [pill('eye-left', 311.4, 416.8, 119, 197.2, c['eyes']), pill('eye-right', 593.6, 416.8, 119, 197.2, c['eyes'])]

def kit():
    c = KIT; X, B, t, cy, top = 448, 384, 76, 348, 61
    a = (top + cy) / 2; k = (cy - top) / 2 / X; low = 962
    r_tip, r_side, r_low = 60, 34, 52
    T, RU, RL, LB = (512, top), (512 + X, a), (512 + X, a + t), (512, cy + t)
    m = lambda p: (1024 - p[0], p[1])
    # the lid: tip, upper right, lower right, then the middle of its front edge
    qT = corner(m(RU), T, RU, r_tip); qU = corner(T, RU, RL, r_side); qL = corner(RU, RL, LB, r_side)
    lo, hi = 0, 1                            # where the top's front edge leaves the rounded corner
    f = lambda p: p[1] - (cy - k * (p[0] - 512))
    for _ in range(60):
        mid = (lo + hi) / 2
        if f(split(qU, mid)[0][2]) < 0: lo = mid
        else: hi = mid
    u1, u2 = split(qU, lo); C = (512, cy)
    rq = lambda q: tuple(m(p) for p in reversed(q))
    Q = lambda q: f'Q{P(q[1], q[2])}'
    lid = f'M{P(qT[0])}{Q(qT)}L{P(qU[0])}{Q(qU)}L{P(qL[0])}{Q(qL)}L{P(LB)}L{P(rq(qL)[0])}{Q(rq(qL))}L{P(rq(qU)[0])}{Q(rq(qU))}Z'
    rim_r = f'M{P(C)}L{P(u2[0])}{Q(u2)}L{P(qL[0])}{Q(qL)}L{P(LB)}Z'
    top_d = f'M{P(qT[0])}{Q(qT)}L{P(u1[0])}{Q(u1)}L{P(C)}L{P(rq(u1)[0])}{Q(rq(u1))}Z'
    # the box under it
    BR, BB = (512 + B, low - k * B), (512, low); up = (512 + B, a + 20)
    qR = corner(up, BR, BB, r_low); qB = corner(BR, BB, m(BR), r_tip); b1, _ = split(qB, .5)
    box = f'M{P(up)}L{P(qR[0])}{Q(qR)}L{P(qB[0])}{Q(qB)}L{P(rq(qR)[0])}{Q(rq(qR))}L{P(m(up))}Z'
    right = f'M{P((512, a + 20), up)}L{P(qR[0])}{Q(qR)}L{P(b1[0])}{Q(b1)}Z'
    head = [path(box, c['left']), path(right, c['right']), path(lid, c['rim_l']), path(rim_r, c['rim_r']), path(top_d, c['top'])]
    return head, [box, lid], [pill('eye-left', 304, 440, 120, 170), pill('eye-right', 600, 440, 120, 170)]

def tessa():
    c = TESSA; cx, cy, r = 384, 512, 192
    drop = 'M512 61.8C706.9 226.4 942 370.9 942 579.2A430 383 0 0 1 82 579.2C82 370.9 317.1 226.4 512 61.8Z'
    head = [path(drop, c['face']),
            f'<rect x="{cx - 40}" y="{cy + r - 64}" width="80" height="216" rx="40" fill="{c["rim"]}" transform="rotate(40 {cx} {cy})"/>',
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c["rim"]}"/>', f'<circle cx="{cx}" cy="{cy}" r="{r - 32}" fill="{c["glass"]}"/>']
    return head, [drop], [pill('eye-left', cx - 66, cy - 98, 132, 196), pill('eye-right', 640, 432, 112, 172)]

FACES = {
 'apps.planner': ('Capt. Helm', helm, 'Steady captain of the apps: the captains’ squircle and eyes, in helm blue.'),
 'apps.builder': ('Kit', kit, 'Hands-on app builder: the builders’ hexagon folded into a box in three oranges, with a lid that closes over both sides.'),
 'apps.reviewer': ('Tessa', tessa, 'Calm, observant reviewer: the reviewers’ drop in petrol, one eye large behind a loupe.')}

HELM_DESC = {'B': 'Steady captain of the apps: the captains’ squircle and eyes, in helm blue over a level horizon.',
             'C': 'Steady captain of the apps: the captains’ squircle in deep blue, with light eyes.'}

def svg(address, light=False, which=None):
    name, draw, desc = FACES[address]; head, outline, eyes = draw(which) if which else draw()
    if draw is helm: desc = HELM_DESC.get(which or CHOICE, desc)
    if light:  # the spec's hairline on paper: under the fills, so only the outer pixel shows
        edge = ''.join(f'<path d="{d}"/>' for d in outline)
        head = [f'<g fill="none" stroke="{INK}" stroke-width="2" opacity=".2">' + edge.replace('/>', ' vector-effect="non-scaling-stroke"/>') + '</g>'] + head
        desc += ' For paper: the same drawing with the 1 px ink hairline at 20 %.'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">\n'
            f'  <title>{name} · {address}</title>\n  <desc>{desc}</desc>\n  <g id="head">\n    ' + '\n    '.join(head)
            + '\n  </g>\n  ' + '\n  '.join(eyes) + '\n</svg>\n')

if __name__ == '__main__':
    out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for a in FACES:
        (out / f'{a}.svg').write_text(svg(a), 'utf-8'); (out / f'{a}-light.svg').write_text(svg(a, True), 'utf-8')
