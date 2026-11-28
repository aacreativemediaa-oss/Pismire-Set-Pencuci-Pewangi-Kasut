import json, sys
P = sys.argv[1]; caps = json.load(open(sys.argv[2])); cuts = json.load(open(sys.argv[3]))
TOTAL = 54.89
K = 'stroke="#000" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"'
ICON = {
 'bag': f'<rect x="18" y="26" width="64" height="66" rx="14" fill="#ff2e7e" {K}/><path d="M36 26 V18 Q36 10 44 10 H56 Q64 10 64 18 V26" fill="none" {K}/><rect x="30" y="52" width="40" height="26" rx="6" fill="#ffd400" {K}/><line x1="30" y1="62" x2="70" y2="62" {K}/>',
 'dorm': f'<rect x="16" y="22" width="68" height="70" fill="#ffd400" {K}/><path d="M10 26 L50 6 L90 26 Z" fill="#ff2e7e" {K}/>' + ''.join(f'<rect x="{x}" y="{y}" width="12" height="12" fill="#fff" {K}/>' for x in (26, 44, 62) for y in (34, 54)) + f'<rect x="42" y="72" width="16" height="20" fill="#fff" {K}/>',
 'shake': f'<rect x="34" y="22" width="32" height="66" rx="8" fill="#ff2e7e" {K}/><rect x="40" y="10" width="20" height="14" rx="4" fill="#fff" {K}/><path d="M18 34 Q12 50 18 66 M82 34 Q88 50 82 66 M8 40 Q4 50 8 60 M92 40 Q96 50 92 60" fill="none" {K}/>',
 'bubbles': f'<circle cx="38" cy="58" r="24" fill="#bfe9ff" {K}/><circle cx="68" cy="40" r="16" fill="#fff" {K}/><circle cx="70" cy="74" r="11" fill="#fff" {K}/><circle cx="30" cy="22" r="9" fill="#bfe9ff" {K}/><path d="M28 50 Q32 42 40 42" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',
 'watch': f'<circle cx="50" cy="56" r="34" fill="#fff" {K}/><rect x="42" y="8" width="16" height="12" rx="3" fill="#ff2e7e" {K}/><line x1="50" y1="56" x2="50" y2="34" {K}/><line x1="50" y1="56" x2="66" y2="64" {K}/><circle cx="50" cy="56" r="4" fill="#000"/>',
 'brush': f'<rect x="10" y="40" width="54" height="20" rx="10" fill="#2a9df4" {K}/><rect x="58" y="30" width="32" height="40" rx="6" fill="#fff" {K}/>' + ''.join(f'<line x1="{x}" y1="70" x2="{x}" y2="88" {K}/>' for x in (64, 72, 80, 88)),
 'cloth': f'<path d="M14 26 Q30 18 50 26 Q70 34 86 26 V78 Q70 86 50 78 Q30 70 14 78 Z" fill="#9aa3ad" {K}/><path d="M24 44 Q38 38 50 44 Q62 50 76 44 M24 60 Q38 54 50 60 Q62 66 76 60" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/>',
 'nowater': f'<path d="M50 10 Q78 46 78 62 A28 28 0 0 1 22 62 Q22 46 50 10 Z" fill="#2a9df4" {K}/><circle cx="50" cy="52" r="42" fill="none" stroke="#ff3b30" stroke-width="9"/><line x1="20" y1="22" x2="80" y2="82" stroke="#ff3b30" stroke-width="9" stroke-linecap="round"/>',
 'cap': f'<path d="M6 40 L50 20 L94 40 L50 60 Z" fill="#222" {K}/><path d="M24 50 V70 Q50 84 76 70 V50" fill="#222" {K}/><path d="M80 44 V70" stroke="#ffd400" stroke-width="5" stroke-linecap="round"/><circle cx="80" cy="74" r="6" fill="#ffd400" {K}/>',
 'cal': f'<rect x="12" y="18" width="76" height="72" rx="10" fill="#fff" {K}/><path d="M12 28 Q12 18 22 18 H78 Q88 18 88 28 V40 H12 Z" fill="#ff2e7e" {K}/><line x1="32" y1="10" x2="32" y2="26" {K}/><line x1="68" y1="10" x2="68" y2="26" {K}/><text x="50" y="78" text-anchor="middle" font-family="Anton" font-size="34" fill="#111">2-3</text>',
 'thumb': f'<path d="M30 46 L46 14 Q58 14 56 30 L54 40 H80 Q90 42 86 54 L78 82 Q76 88 68 88 H30 Z" fill="#ffd400" {K}/><rect x="10" y="44" width="20" height="46" rx="4" fill="#ff2e7e" {K}/>',
 'eye': f'<path d="M6 50 Q50 6 94 50 Q50 94 6 50 Z" fill="#fff" {K}/><circle cx="50" cy="50" r="18" fill="#2a9df4" {K}/><circle cx="50" cy="50" r="7" fill="#000"/>',
 'dirty': f'<path d="M8 70 L12 42 L34 46 Q46 58 62 56 L86 62 Q94 66 92 76 V82 H8 Z" fill="#e9e4d4" {K}/><circle cx="30" cy="60" r="5" fill="#8a6a3a"/><circle cx="52" cy="70" r="6" fill="#8a6a3a"/><circle cx="74" cy="72" r="4" fill="#8a6a3a"/><circle cx="78" cy="22" r="16" fill="#ff3b30" {K}/><path d="M71 15 L85 29 M85 15 L71 29" stroke="#fff" stroke-width="5" stroke-linecap="round"/>',
 'clean': f'<path d="M8 70 L12 42 L34 46 Q46 58 62 56 L86 62 Q94 66 92 76 V82 H8 Z" fill="#fff" {K}/><circle cx="78" cy="22" r="16" fill="#3ccf4e" {K}/><path d="M70 22 L76 28 L87 16" fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/><path d="M26 18 L29 26 L37 29 L29 32 L26 40 L23 32 L15 29 L23 26 Z" fill="#ffd400" {K}/>',
 'sparkle': f'<path d="M40 10 L47 33 L70 40 L47 47 L40 70 L33 47 L10 40 L33 33 Z" fill="#ffd400" {K}/><path d="M74 54 L78 66 L90 70 L78 74 L74 86 L70 74 L58 70 L70 66 Z" fill="#fff" {K}/>',
 'shoe': f'<path d="M6 66 L10 34 L34 38 Q46 52 62 50 L88 56 Q96 60 94 72 V80 H6 Z" fill="#fff" {K}/><line x1="6" y1="70" x2="94" y2="70" {K}/><path d="M36 42 L44 36 M42 48 L50 42" {K}/>',
 'spray': f'<rect x="30" y="34" width="34" height="58" rx="8" fill="#ff2e7e" {K}/><rect x="36" y="20" width="22" height="16" rx="4" fill="#fff" {K}/><rect x="56" y="22" width="10" height="8" fill="#000"/>' + ''.join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#2a9df4"/>' for x, y in ((76, 18), (84, 26), (90, 14), (80, 34), (92, 32))),
 'shield': f'<path d="M50 6 L88 20 V48 Q88 76 50 94 Q12 76 12 48 V20 Z" fill="#3ccf4e" {K}/><path d="M32 50 L45 63 L70 36" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>',
 'fresh': f'<path d="M20 80 Q20 26 82 18 Q84 74 26 82 Z" fill="#3ccf4e" {K}/><path d="M26 76 Q46 54 70 32" fill="none" {K}/>',
 'tag': f'<path d="M50 8 H88 V46 L46 88 L10 52 Z" fill="#ffd400" {K}/><circle cx="72" cy="24" r="6" fill="#fff" {K}/><text x="46" y="62" text-anchor="middle" font-family="Anton" font-size="30" fill="#111" transform="rotate(-45 46 52)">%</text>',
 'cart': f'<path d="M6 16 H20 L32 66 H80 L90 30 H24" fill="none" {K}/><path d="M24 30 H90 L80 66 H32 Z" fill="#ff2e7e" {K}/><circle cx="38" cy="82" r="7" fill="#fff" {K}/><circle cx="74" cy="82" r="7" fill="#fff" {K}/>',
}
# (icon, start, end, label)
SEQ = [('bag', 0.0, 3.62, ''), ('dorm', 3.70, 7.28, ''), ('shake', 7.36, 10.42, ''), ('bubbles', 10.50, 14.00, ''),
       ('watch', 14.08, 17.60, '30 SAAT'), ('brush', 17.68, 19.94, ''), ('watch', 20.02, 21.30, '1 MINIT'),
       ('cloth', 21.38, 24.14, ''), ('nowater', 24.22, 25.46, ''), ('cap', 25.54, 28.06, ''), ('cal', 28.14, 30.40, 'BULAN'),
       ('thumb', 30.48, 31.64, ''), ('eye', 31.72, 32.68, ''), ('dirty', 32.76, 33.98, 'SEBELUM'), ('clean', 34.06, 36.94, 'SELEPAS'),
       ('sparkle', 37.02, 38.46, ''), ('shoe', 38.54, 41.98, ''), ('spray', 42.06, 43.76, ''), ('shield', 43.84, 47.78, ''),
       ('fresh', 47.86, 49.56, ''), ('tag', 49.64, 51.02, ''), ('cart', 52.62, TOTAL, '')]
badges = []
tweens = []
for i, (ic, s, e, lab) in enumerate(SEQ):
    h = 196 if lab else 170
    lab_html = f'<div class="blab">{lab}</div>' if lab else ''
    badges.append(f'<div id="b{i}" class="badge-ic" style="height:{h}px"><svg viewBox="0 0 100 100">{ICON[ic]}</svg>{lab_html}</div>')
    tweens.append(f'tl.fromTo("#b{i}", {{ opacity: 0, scale: 0.2, rotation: -25 }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "back.out(2.4)" }}, {s});')
    tweens.append(f'tl.to("#b{i}", {{ rotation: 6, duration: 0.5, yoyo: true, repeat: {max(1, int((e - s - 0.8) / 0.5))}, ease: "sine.inOut" }}, {s + 0.3:.2f});')
    if e < TOTAL:
        tweens.append(f'tl.to("#b{i}", {{ opacity: 0, scale: 0.5, duration: 0.08 }}, {e:.2f});')
# SFX
dur = {'whoosh': 0.55, 'swoosh': 0.3, 'pop': 0.12, 'ding': 1.2, 'impact': 0.9, 'chaching': 1.2, 'zap': 0.25, 'riser': 1.0, 'tick': 0.04, 'spray': 0.5}
VOL = {'impact': 0.035, 'riser': 0.04, 'chaching': 0.09, 'pop': 0.11, 'whoosh': 0.07, 'swoosh': 0.06, 'ding': 0.07, 'zap': 0.05, 'spray': 0.06, 'tick': 0.1}
sfx = [(s, 'pop') for _, s, _, _ in SEQ]
sfx += [(round(c, 2), 'swoosh') for c in cuts]
sfx += [(0.0, 'impact'), (8.50, 'spray'), (15.36, 'tick'), (15.64, 'tick'), (20.44, 'tick'), (34.10, 'ding'), (37.70, 'ding'),
        (50.52, 'chaching'), (51.10, 'whoosh'), (51.78, 'pop'), (53.12, 'ding')]
sfx.sort()
aud = []
for i, (t, n) in enumerate(sfx):
    aud.append(f'<audio id="sfx{i:02d}" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{dur[n]}" data-volume="{VOL[n]}"></audio>')
h = open(sys.argv[4]).read()
for k, v in {'__BADGES__': '\n        '.join(badges), '__BADGETWEENS__': '\n      '.join(tweens), '__AUDIO__': '\n      '.join(aud),
             '__CAPS__': json.dumps(caps, ensure_ascii=False), '__TOTAL__': str(TOTAL)}.items():
    h = h.replace(k, v)
open(P + '/index.html', 'w').write(h)
print('ok', len(SEQ), 'icons', len(sfx), 'sfx')
