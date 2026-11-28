import json, sys, re
d=json.load(open(sys.argv[1]))
W=[]
for s in d:
    for w in s['words']:
        W.append([w['w'].strip(), round(w['s'],2), round(w['e'],2)])
# merge "1" "-2" and "2" "-3"
M=[]
for w in W:
    if M and w[0].startswith('-'):
        M[-1]=[M[-1][0]+w[0],M[-1][1],w[2]]
    else: M.append(w)
HIDE=[(0,4.25),(44.90,48.0)]
KEY={'jimat','berkilat','sekolah','pencuci','portable','asrama','goncang','spray','buih','tebal','30','saat','sental','berus','minit','microfiber','air','kolej','2-3','bulan','berbaloi','sebelum','selepas','beza','berkilat','sukan','kerja','pewangi','antibakterial','bau','murah','beg','kuning','check','out','sekarang'}
def hidden(t): return any(a<=t<b for a,b in HIDE)
vis=[w for w in M if not hidden(w[1]+0.01)]
groups=[]; cur=[]
for i,w in enumerate(vis):
    cur.append(w)
    txt=' '.join(x[0] for x in cur)
    nxt=vis[i+1] if i+1<len(vis) else None
    punct=w[0][-1] in ',.?!'
    gap = nxt is None or nxt[1]-w[2]>0.6
    part = nxt is not None and re.sub(r'[^a-z]','',nxt[0].lower()) in {'tau','ni','je','dah','kan','nanti','juga','sangat','tu','sikit','saat','bulan','minit','gila','pun','sekali','cuci'} and not punct and nxt[1]-w[2]<0.4
    if part: continue
    if w[2] in (): groups.append(cur); cur=[]; continue
    if len(cur)>=3 or punct or gap or (nxt and len(txt+' '+nxt[0])>19):
        groups.append(cur); cur=[]
if cur: groups.append(cur)
out=[]
for gi,g in enumerate(groups):
    start=g[0][1]; end=g[-1][2]+0.25
    if gi+1<len(groups): end=min(end if groups[gi+1][0][1]-g[-1][2]>0.6 else groups[gi+1][0][1], groups[gi+1][0][1])
    words=[]
    for w in g:
        t=w[0].upper().rstrip(',.')
        k=re.sub(r'[^a-z0-9-]','',w[0].lower()) in KEY
        words.append({"t":t,"s":w[1],"k":k})
    out.append({"s":round(start,2),"e":round(end,2),"w":words})
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False)
for g in out: print(f"{g['s']:6.2f}-{g['e']:6.2f}  "+' '.join(('*'+w['t']+'*') if w['k'] else w['t'] for w in g['w']))
