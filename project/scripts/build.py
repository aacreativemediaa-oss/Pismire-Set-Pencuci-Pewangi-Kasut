import json, sys
P=sys.argv[1]; caps=json.load(open(sys.argv[2]))
TOTAL=39.5
shots=[("c01",0.00,3.10),("c02",3.10,4.45),("c03",7.55,3.90),("c04",11.45,2.90),("c05",14.35,2.55),
       ("c06",16.90,5.55),("c07",22.45,3.45),("c08",25.90,5.50),("c09",31.40,4.55),("c10",35.95,3.55)]
cuts=[s for _,s,_ in shots[1:]]
videos="\n        ".join(f'<video id="v{id}" class="shot clip" src="assets/clips/{id}.mp4" data-start="{s}" data-duration="{d}" data-media-start="0" data-has-audio="true" data-volume="1" playsinline></video>' for id,s,d in shots)
# clamp caption ends to the next cut
for g in caps:
    nxt=[c for c in cuts if c>g['s']]
    if nxt: g['e']=round(min(g['e'],nxt[0]),2)
dur={'whoosh':0.55,'swoosh':0.3,'pop':0.12,'ding':1.2,'impact':0.9,'chaching':1.2,'zap':0.25,'riser':1.0,'tick':0.04,'spray':0.5}
sfx=[(0.00,'impact',0.30),(0.30,'whoosh',0.16),(0.45,'swoosh',0.14),
     (3.10,'whoosh',0.12),(4.50,'pop',0.22),(5.75,'pop',0.22),(6.55,'pop',0.2),
     (7.55,'swoosh',0.12),(8.22,'zap',0.14),(10.30,'zap',0.14),
     (11.45,'whoosh',0.12),(12.55,'spray',0.16),(12.6,'impact',0.18),(13.35,'swoosh',0.14),
     (14.35,'swoosh',0.12),(14.42,'pop',0.22),(14.95,'pop',0.2),(16.30,'ding',0.14),
     (16.90,'whoosh',0.12),(18.95,'pop',0.22),(20.15,'pop',0.22),(20.55,'ding',0.14),
     (22.45,'swoosh',0.12),(22.55,'pop',0.2),(23.05,'whoosh',0.12),(25.45,'chaching',0.2),
     (25.90,'whoosh',0.12),(25.98,'pop',0.2),
     (26.84,'pop',0.22),(27.62,'pop',0.22),(28.73,'pop',0.22),(29.62,'pop',0.22),(30.52,'pop',0.22),
     (31.40,'whoosh',0.12),(32.25,'chaching',0.2),(33.25,'swoosh',0.14),(34.50,'pop',0.2),(34.95,'riser',0.12),
     (35.95,'impact',0.22),(36.02,'zap',0.12),(37.25,'impact',0.28),(37.95,'ding',0.18),(38.15,'tick',0.2)]
aud=['<audio id="vo" src="assets/vo.wav" data-start="0" data-duration="38.89" data-volume="1"></audio>']
for i,(t,n,v) in enumerate(sfx):
    VOL={'impact':0.035,'riser':0.04,'chaching':0.09,'pop':0.11,'whoosh':0.07,'swoosh':0.07,'ding':0.07,'zap':0.05,'spray':0.06,'tick':0.1}
    v=VOL[n]
    aud.append(f'<audio id="sfx{i:02d}" src="assets/sfx/{n}.wav" data-start="{t}" data-duration="{dur[n]}" data-volume="{v}"></audio>')
audio="\n      ".join(aud)
fam_colors=['#ff2e7e','#ffd400','#c6ff00','#ff8a00']; fam_sizes=[130,120,96,86]
family="".join(f'<svg class="fam" style="display:inline-block;width:{s}px;height:{int(s*1.3)}px;margin:0 6px;vertical-align:bottom" viewBox="0 0 100 130"><circle cx="50" cy="30" r="24" fill="{c}" stroke="#000" stroke-width="6"/><path d="M10 126 V96 Q10 64 50 64 Q90 64 90 96 V126 Z" fill="{c}" stroke="#000" stroke-width="6"/></svg>' for c,s in zip(fam_colors,fam_sizes))
ic={
 'KASUT':'<path d="M6 70 L10 40 L34 44 Q46 58 62 56 L88 62 Q96 66 94 76 L94 82 H6 Z" fill="#fff" stroke="#000" stroke-width="6" stroke-linejoin="round"/><line x1="6" y1="72" x2="94" y2="72" stroke="#000" stroke-width="5"/>',
 'STOKIN':'<path d="M34 8 H62 V56 L80 70 Q92 82 80 92 Q70 98 58 88 L34 66 Z" fill="#fff" stroke="#000" stroke-width="6" stroke-linejoin="round"/><line x1="34" y1="22" x2="62" y2="22" stroke="#000" stroke-width="5"/>',
 'TOPI':'<path d="M16 64 Q16 24 50 24 Q84 24 84 64 Z" fill="#fff" stroke="#000" stroke-width="6" stroke-linejoin="round"/><path d="M50 64 H96 Q96 76 80 76 H16 Q8 76 8 70 Z" fill="#fff" stroke="#000" stroke-width="6" stroke-linejoin="round"/>',
 'BEG':'<rect x="12" y="34" width="76" height="56" rx="10" fill="#fff" stroke="#000" stroke-width="6"/><path d="M34 34 V22 Q34 14 42 14 H58 Q66 14 66 22 V34" fill="none" stroke="#000" stroke-width="6"/>',
 'RAK KASUT':'<rect x="10" y="10" width="80" height="80" rx="6" fill="#fff" stroke="#000" stroke-width="6"/><line x1="10" y1="38" x2="90" y2="38" stroke="#000" stroke-width="5"/><line x1="10" y1="64" x2="90" y2="64" stroke="#000" stroke-width="5"/><rect x="20" y="24" width="24" height="10" fill="#000"/><rect x="54" y="50" width="24" height="10" fill="#000"/><rect x="24" y="76" width="24" height="10" fill="#000"/>',
}
items=[('KASUT',26.84),('STOKIN',27.62),('TOPI',28.73),('BEG',29.62),('RAK KASUT',30.52)]
pills="\n          ".join(f'<div id="g8-p{i}" class="pill"><span class="ic"><svg viewBox="0 0 100 100">{ic[n]}</svg></span><span>✓ {n}</span></div>' for i,(n,t) in enumerate(items))
tw="\n      ".join(f'popIn("#g8-p{i}", {t-0.04:.2f});' for i,(n,t) in enumerate(items))
h=open(sys.argv[3]).read()
for k,v in {'__VIDEOS__':videos,'__AUDIO__':audio,'__FAMILY__':family,'__PILLS__':pills,'__PILLTWEENS__':tw,
            '__CUTS__':json.dumps(cuts),'__CAPS__':json.dumps(caps,ensure_ascii=False),'__TOTAL__':str(TOTAL),'__CTADUR__':f"{TOTAL-35.95:.2f}"}.items():
    h=h.replace(k,v)
open(P+'/index.html','w').write(h)
print("ok")
