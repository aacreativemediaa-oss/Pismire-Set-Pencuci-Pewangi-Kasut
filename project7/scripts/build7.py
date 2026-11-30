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

TOTAL = 58.39
SEQ = []
def NUM(n): return f'<text x="50" y="72" text-anchor="middle" font-family="Anton" font-size="62" fill="#111">{n}</text>'
WARN = '<path d="M50 10 L94 88 H6 Z" fill="#ff3b30" stroke="#000" stroke-width="6" stroke-linejoin="round"/><rect x="45" y="36" width="10" height="28" fill="#fff"/><rect x="45" y="70" width="10" height="10" fill="#fff"/>'
PILLS = [
    (7.95, [(4.92, WARN, 'KASUT LUSUH & BERDAKI', True), (6.68, WARN, 'JANGAN BUANG DULU!', True)]),
    (11.90, [(8.62, 'coin', 'JANGAN BAZIR DUIT', False), (10.90, 'spray', 'CUCI GUNA PENCUCI NI', False)]),
    (17.40, [(12.82, 'bubbles', 'SABUN TEBAL', False), (13.66, CHECK, 'DEEP CLEAN', False), (15.78, CHECK, 'KOTORAN DEGIL HILANG', False)]),
    (23.95, [(18.98, NUM(1), 'SPRAY', False), (21.70, NUM(2), 'TUNGGU 30 SAAT', False)]),
    (27.33, [(24.52, NUM(3), 'SENTAL DENGAN BERUS', False), (26.52, 'watch', '1 MINIT', False)]),
    (32.85, [(29.12, NUM(4), 'LAP DENGAN KAIN', False), (30.82, 'nowater', 'TAK PERLU BILAS', False), (32.00, 'thumb', 'SENANG', False)]),
    (36.45, [(34.04, CROSS, 'SEBELUM: LUSUH & KOTOR', True)]),
    (38.75, [(37.02, CHECK, 'SELEPAS: BERSIH', False)]),
    (43.30, [(39.82, 'sparkle', 'BERKILAT', False), (42.12, 'shoe', 'SEMUA JENIS KASUT', False)]),
    (47.65, [(44.24, 'cal', '3-4 BULAN', False), (46.16, 'spray', '+ SET PEWANGI', False), (47.10, 'thumb', 'LAGI BERBALOI', False)]),
    (52.75, [(48.28, 'shoe', 'KASUT', False), (48.94, CHECK, 'STOKIN', False), (50.16, 'cap', 'TOPI', False), (50.96, 'bag', 'BEG', False), (51.70, 'dorm', 'RAK', False)]),
    (TOTAL + 1, [(53.46, 'tag', 'HARGA MURAH', False), (54.42, WARN, 'RUGI TAK GRAB!', True), (56.20, WARN, 'SEBELUM STOK HABIS', True), (57.32, 'cart', 'CHECK OUT SEKARANG', False)]),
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
sfx += [(0.0, 'impact'), (0.12, 'whoosh'), (1.62, 'whoosh'), (4.88, 'zap'), (8.62, 'chaching'), (21.70, 'tick'), (21.94, 'tick'), (26.52, 'tick'), (26.66, 'tick'),
        (34.00, 'zap'), (37.02, 'ding'), (39.82, 'ding'), (53.46, 'chaching'), (54.38, 'zap')]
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
