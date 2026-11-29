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

TOTAL = 65.27
SEQ = []
def NUM(n): return f'<text x="50" y="72" text-anchor="middle" font-family="Anton" font-size="62" fill="#111">{n}</text>'
WARN = '<path d="M50 10 L94 88 H6 Z" fill="#ff3b30" stroke="#000" stroke-width="6" stroke-linejoin="round"/><rect x="45" y="36" width="10" height="28" fill="#fff"/><rect x="45" y="70" width="10" height="10" fill="#fff"/>'
PILLS = [
    (7.40, [(5.58, 'shoe', 'AKTIVITI SUKAN', False)]),
    (10.20, [(9.38, WARN, '2-3 HARI DAH KOTOR!', True)]),
    (14.10, [(11.58, CHECK, 'SENANG GUNA', False), (13.04, 'thumb', 'BUDAK SEKOLAH RENDAH PUN BOLEH', False)]),
    (20.85, [(15.22, NUM(1), 'GONCANG', False), (17.28, NUM(2), 'BUKA PENUTUP', False), (19.14, NUM(3), 'SPRAY SELURUH KASUT', False)]),
    (25.95, [(22.72, 'spray', 'BOTOL AEROSOL', False), (24.30, 'bubbles', 'PICIT, BUIH KELUAR', False)]),
    (29.85, [(27.68, 'bubbles', 'BUIH PEKAT', False), (28.90, 'thumb', 'PUAS HATI', False)]),
    (33.90, [(32.80, 'watch', 'TUNGGU 30 SAAT', False)]),
    (38.30, [(34.96, 'brush', 'SENTAL DENGAN BERUS', False), (37.58, 'watch', '1 MINIT', False)]),
    (41.70, [(39.68, 'cloth', 'LAP MICROFIBER', False)]),
    (45.95, [(43.04, CROSS, 'SEBELUM: KOTOR & LUSUH', True)]),
    (50.30, [(46.64, CHECK, 'SELEPAS: MACAM BARU', False), (49.36, 'sparkle', 'BERKILAT', False)]),
    (55.65, [(51.30, 'spray', '+ SET PEWANGI', False), (52.84, 'shield', 'ANTIBAKTERIA', False), (54.44, CHECK, 'TAK HAPAK', False)]),
    (59.20, [(56.30, 'shoe', 'KASUT', False), (56.84, 'cap', 'TOPI', False), (57.50, 'bag', 'BEG', False), (58.62, 'dorm', 'RAK', False)]),
    (TOTAL + 1, [(60.28, 'tag', 'HARGA MURAH', False), (61.82, 'cart', 'GRAB CEPAT!', False), (62.58, WARN, 'SEBELUM TERLEPAS!', True)]),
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
sfx += [(0.0, 'impact'), (0.12, 'whoosh'), (2.36, 'whoosh'), (9.34, 'zap'), (32.80, 'tick'), (33.08, 'tick'), (37.58, 'tick'), (37.68, 'tick'),
        (43.00, 'zap'), (46.64, 'ding'), (49.36, 'ding'), (60.28, 'chaching'), (61.82, 'whoosh'), (62.54, 'zap')]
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
