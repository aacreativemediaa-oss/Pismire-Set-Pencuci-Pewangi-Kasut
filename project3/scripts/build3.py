import json, sys, re
P = sys.argv[1]; caps = json.load(open(sys.argv[2])); cuts = json.load(open(sys.argv[3])); tpl = sys.argv[4]
src = open(sys.argv[5]).read()  # build2.py: reuse ICON + K definitions
ns = {}
exec(src[src.index('K = '):src.index('# (icon, start, end, label)')], ns)
ICON = ns['ICON']
ICON['coin'] = ('<circle cx="50" cy="50" r="38" fill="#ffd400" stroke="#000" stroke-width="5"/><circle cx="50" cy="50" r="27" fill="none" stroke="#000" stroke-width="4"/>'
                '<text x="50" y="62" text-anchor="middle" font-family="Anton" font-size="32" fill="#111">RM</text>')
CHECK = '<path d="M22 52 L42 72 L80 30" fill="none" stroke="#000" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>'
CROSS = '<path d="M26 26 L74 74 M74 26 L26 74" stroke="#ff3b30" stroke-width="13" stroke-linecap="round"/>'
TOTAL = 47.94

# top-right icon badges (icon, start, end, label)
SEQ = [('bag', 0.0, 4.24, ''), ('dorm', 4.32, 7.04, ''), ('thumb', 7.12, 8.36, ''), ('bubbles', 8.42, 12.22, ''),
       ('watch', 12.30, 15.54, '30 SAAT'), ('brush', 15.62, 19.80, ''), ('watch', 19.86, 21.04, '1 MINIT'),
       ('cloth', 21.12, 23.62, ''), ('nowater', 23.70, 25.18, ''), ('eye', 25.26, 26.30, ''),
       ('dirty', 26.36, 28.10, 'SEBELUM'), ('clean', 28.16, 29.94, 'SELEPAS'), ('sparkle', 30.00, 31.70, ''),
       ('spray', 31.78, 34.74, ''), ('thumb', 34.80, 36.10, ''), ('cal', 36.16, 39.20, 'BULAN'), ('coin', 39.28, 42.44, ''),
       ('tag', 42.52, 43.62, ''), ('cart', 43.68, TOTAL, '')]

# pill groups: (group end, [(start, icon, text, red?)])
PILLS = [
    (7.04, [(5.90, 'dorm', 'ANAK ASRAMA', False)]),
    (12.22, [(8.82, 'bubbles', 'BUIH TEBAL', False), (10.68, CHECK, 'PICIT SIKIT JE', False)]),
    (15.54, [(14.34, 'watch', 'BIAR 30 SAAT', False)]),
    (21.04, [(16.30, 'brush', 'SENTAL', False), (19.86, 'watch', '1 MINIT', False)]),
    (25.18, [(21.86, 'cloth', 'LAP MICROFIBER', False), (24.10, 'nowater', 'TAK PERLU BILAS', False)]),
    (29.94, [(26.72, CROSS, 'SEBELUM', True), (28.16, CHECK, 'SELEPAS', False)]),
    (31.70, [(30.96, 'sparkle', 'BERKILAT', False)]),
    (36.10, [(33.74, 'spray', '+ SET PEWANGI', False), (35.22, 'thumb', 'BERBALOI', False)]),
    (39.20, [(38.10, 'cal', '2-3 BULAN', False)]),
    (42.44, [(39.96, 'spray', 'PENCUCI + PEWANGI', False), (41.68, 'coin', 'JIMAT GILA', False)]),
    (45.60, [(43.18, 'tag', 'HARGA MURAH', False)]),
]
SEQ = []  # corner icon badges removed at user's request
badges, tw = [], []
for i, (ic, s, e, lab) in enumerate(SEQ):
    h = 196 if lab else 170
    lab_html = f'<div class="blab">{lab}</div>' if lab else ''
    badges.append(f'<div id="b{i}" class="badge-ic" style="height:{h}px"><svg viewBox="0 0 100 100">{ICON[ic]}</svg>{lab_html}</div>')
    tw.append(f'tl.fromTo("#b{i}", {{ opacity: 0, scale: 0.2, rotation: -25 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.4)" }}, {s});')
    tw.append(f'tl.to("#b{i}", {{ rotation: 6, duration: 0.5, yoyo: true, repeat: {max(1, int((e - s - 0.8) / 0.5))}, ease: "sine.inOut" }}, {s + 0.3:.2f});')
    if e < TOTAL:
        tw.append(f'tl.to("#b{i}", {{ opacity: 0, scale: 0.5, duration: 0.08 }}, {e:.2f});')
rows, ptw, pill_times = [], [], []
for gi, (gend, items) in enumerate(PILLS):
    ph = []
    for pi, (t, ic, txt, red) in enumerate(items):
        svg = ICON[ic] if ic in ICON else ic
        pid = f'p{gi}_{pi}'
        ph.append(f'<div id="{pid}" class="pill{" red" if red else ""}"><span class="ic"><svg viewBox="0 0 100 100">{svg}</svg></span><span>{txt}</span></div>')
        ptw.append(f'tl.fromTo("#{pid}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.4)" }}, {t - 0.04:.2f});')
        ptw.append(f'tl.to("#{pid}", {{ opacity: 0, scale: 0.7, duration: 0.12 }}, {gend - 0.12:.2f});')
        pill_times.append(round(t - 0.04, 2))
    rows.append(f'<div class="pill-row" id="row{gi}">' + ''.join(ph) + '</div>')

dur = {'whoosh': 0.55, 'swoosh': 0.3, 'pop': 0.12, 'ding': 1.2, 'impact': 0.9, 'chaching': 1.2, 'zap': 0.25, 'riser': 1.0, 'tick': 0.04, 'spray': 0.5}
VOL = {'impact': 0.035, 'riser': 0.04, 'chaching': 0.09, 'pop': 0.11, 'whoosh': 0.07, 'swoosh': 0.06, 'ding': 0.07, 'zap': 0.05, 'spray': 0.06, 'tick': 0.1}
sfx = [(s, 'pop') for _, s, _, _ in SEQ[1:]] + [(t, 'pop') for t in pill_times]
sfx += [(round(c, 2), 'swoosh') for c in cuts]
sfx += [(0.0, 'impact'), (0.12, 'whoosh'), (2.40, 'whoosh'), (14.34, 'tick'), (14.58, 'tick'), (19.86, 'tick'), (20.04, 'tick'),
        (24.10, 'zap'), (26.72, 'zap'), (28.16, 'ding'), (30.96, 'ding'), (41.68, 'chaching'), (43.18, 'chaching'), (44.90, 'whoosh')]
# drop near-duplicate pops (badge + pill landing on the same instant)
sfx.sort(); clean = []
for t, n in sfx:
    if n == 'pop' and any(abs(t - t2) < 0.08 and n2 == 'pop' for t2, n2 in clean):
        continue
    clean.append((t, n))
aud = [f'<audio id="sfx{i:02d}" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{dur[n]}" data-volume="{VOL[n]}"></audio>' for i, (t, n) in enumerate(clean)]
h = open(tpl).read()
for k, v in {'__BADGES__': '\n        '.join(badges), '__BADGETWEENS__': '\n      '.join(tw), '__PILLROWS__': '\n      '.join(rows),
             '__PILLTWEENS__': '\n      '.join(ptw), '__AUDIO__': '\n      '.join(aud),
             '__CAPS__': json.dumps(caps, ensure_ascii=False), '__TOTAL__': str(TOTAL)}.items():
    h = h.replace(k, v)
open(P + '/index.html', 'w').write(h)
print('ok', len(SEQ), 'badges', sum(len(x[1]) for x in PILLS), 'pills', len(clean), 'sfx')
