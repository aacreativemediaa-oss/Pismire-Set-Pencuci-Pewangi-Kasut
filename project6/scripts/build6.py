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

TOTAL = 58.60
SEQ = []
def NUM(n): return f'<text x="50" y="72" text-anchor="middle" font-family="Anton" font-size="62" fill="#111">{n}</text>'
WARN = '<path d="M50 10 L94 88 H6 Z" fill="#ff3b30" stroke="#000" stroke-width="6" stroke-linejoin="round"/><rect x="45" y="36" width="10" height="28" fill="#fff"/><rect x="45" y="70" width="10" height="10" fill="#fff"/>'
PILLS = [
    (8.20, [(5.10, WARN, 'KASUT LUSUH & BERDAKI', True), (6.42, WARN, 'JANGAN BUANG DULU!', True)]),
    (11.30, [(9.00, 'spray', 'GUNA PENCUCI NI', False), (10.04, 'coin', 'JIMAT DUIT', False)]),
    (15.20, [(12.28, 'bubbles', 'DEEP CLEAN', False), (14.44, CHECK, 'KOTORAN DEGIL HILANG', False)]),
    (18.20, [(16.08, CHECK, 'SENANG GUNA', False), (17.12, 'thumb', 'BUDAK SEKOLAH RENDAH PUN BOLEH', False)]),
    (21.65, [(18.70, NUM(1), 'SPRAY', False), (20.64, NUM(2), 'TUNGGU 30 SAAT', False)]),
    (27.00, [(23.90, NUM(3), 'SENTAL DENGAN BERUS', False), (25.80, 'watch', '1 MINIT', False)]),
    (31.95, [(28.60, NUM(4), 'LAP DENGAN KAIN', False), (30.10, 'nowater', 'TAK PERLU BILAS', False)]),
    (35.75, [(33.36, CROSS, 'SEBELUM: KOTOR & LUSUH', True)]),
    (39.55, [(36.44, CHECK, 'SELEPAS', False), (37.76, 'sparkle', 'BERSIH & BERKILAT', False)]),
    (41.70, [(40.52, 'shoe', 'SEMUA JENIS KASUT', False)]),
    (44.10, [(43.32, 'cal', '3-4 BULAN', False)]),
    (46.60, [(45.06, 'spray', '+ SET PEWANGI', False), (46.10, 'thumb', 'LAGI BERBALOI', False)]),
    (51.55, [(47.22, 'shoe', 'KASUT', False), (48.18, CHECK, 'STOKIN', False), (49.20, 'cap', 'TOPI', False), (49.88, 'bag', 'BEG', False), (51.00, 'dorm', 'RAK', False)]),
    (TOTAL + 1, [(53.84, 'tag', 'HARGA MURAH', False), (54.52, WARN, 'RUGI TAK GRAB!', True), (56.18, WARN, 'STOK TAK BANYAK!', True), (57.42, 'cart', 'CHECK OUT SEKARANG', False)]),
]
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
sfx += [(0.0, 'impact'), (0.12, 'whoosh'), (2.06, 'whoosh'), (5.06, 'zap'), (20.90, 'tick'), (21.08, 'tick'), (25.80, 'tick'), (26.20, 'tick'),
        (33.32, 'zap'), (36.44, 'ding'), (38.60, 'ding'), (10.04, 'chaching'), (53.84, 'chaching'), (52.40, 'whoosh'), (54.48, 'zap')]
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
