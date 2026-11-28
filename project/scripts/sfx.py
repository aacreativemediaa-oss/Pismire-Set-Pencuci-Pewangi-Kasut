import numpy as np, wave, sys, os
SR=48000; out=sys.argv[1]; rng=np.random.default_rng(7)
def save(name,x,peak=0.9):
    x=np.asarray(x,dtype=np.float64); x=x/ (np.max(np.abs(x))+1e-9)*peak
    st=np.stack([x,x],1); d=(st*32767).astype(np.int16)
    w=wave.open(os.path.join(out,name+'.wav'),'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(d.tobytes()); w.close()
def t(d): return np.arange(int(SR*d))/SR
def env(n,a,r):  # attack/release fractions
    e=np.ones(n); A=max(1,int(n*a)); R=max(1,int(n*r)); e[:A]=np.linspace(0,1,A); e[-R:]*=np.linspace(1,0,R)**2; return e
def lp(x,alpha):  # one-pole lowpass, alpha array or scalar
    y=np.zeros_like(x); a=np.broadcast_to(alpha,x.shape); s=0.0
    for i in range(len(x)): s+=a[i]*(x[i]-s); y[i]=s
    return y
def bp_noise(d,f0,f1):
    n=int(SR*d); x=rng.standard_normal(n); fc=np.geomspace(f0,f1,n); a=1-np.exp(-2*np.pi*fc/SR)
    l1=lp(x,a); l2=lp(l1,a); return l1-l2*0.7
# whoosh: noise sweep up then down
n=int(SR*0.55); fc=np.concatenate([np.geomspace(300,4000,n//2),np.geomspace(4000,500,n-n//2)])
x=rng.standard_normal(n); a=1-np.exp(-2*np.pi*fc/SR); y=lp(lp(x,a),a)*np.sin(np.linspace(0,np.pi,n))**1.5
save('whoosh',y,0.8)
# swoosh: shorter, higher
n=int(SR*0.3); fc=np.geomspace(1500,7000,n); x=rng.standard_normal(n); a=1-np.exp(-2*np.pi*fc/SR); y=(x-lp(x,a*0.3))*np.sin(np.linspace(0,np.pi,n))**2
save('swoosh',lp(y,0.6),0.7)
# pop: pitch-drop sine blip
tt=t(0.12); f=np.geomspace(900,250,len(tt)); ph=2*np.pi*np.cumsum(f)/SR; y=np.sin(ph)*np.exp(-tt*40)
save('pop',y,0.85)
# ding: bell partials
tt=t(1.2); y=sum(a*np.sin(2*np.pi*f*tt)*np.exp(-tt*dcy) for f,a,dcy in [(1318,1,3.5),(2637,0.5,5),(3951,0.25,7),(5274,0.12,9)])
y[:int(SR*0.003)]*=np.linspace(0,1,int(SR*0.003)); save('ding',y,0.7)
# impact: low thump + noise burst
tt=t(0.9); f=np.geomspace(140,38,len(tt)); y=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*5)
nz=lp(rng.standard_normal(len(tt)),0.15)*np.exp(-tt*25)*0.8; y=np.tanh((y+nz)*2.2)
save('impact',y,0.95)
# cha-ching: two metallic hits + coin shimmer
def metal(d,base):
    tt=t(d); return sum(np.sin(2*np.pi*base*r*tt)*np.exp(-tt*(6+i*2))/(1+i) for i,r in enumerate([1,2.76,5.4,8.93]))
a=metal(0.25,1800); b=metal(1.0,2400); y=np.zeros(int(SR*1.2)); y[:len(a)]+=a; o=int(SR*0.13); y[o:o+len(b)]+=b[:len(y)-o]
sh=rng.standard_normal(len(y))*np.exp(-t(1.2)*4)*0.15; sh=sh-lp(sh,0.3); y+=sh; save('chaching',y,0.75)
# zap
tt=t(0.25); f=np.geomspace(2400,200,len(tt)); y=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*np.exp(-tt*12); save('zap',lp(y,0.3),0.5)
# riser: noise + rising tone
tt=t(1.0); fc=np.geomspace(200,6000,len(tt)); x=rng.standard_normal(len(tt)); a=1-np.exp(-2*np.pi*fc/SR); y=lp(x,a)*(tt/tt[-1])**2
tone=np.sin(2*np.pi*np.cumsum(np.geomspace(200,1200,len(tt)))/SR)*(tt/tt[-1])**2*0.3; save('riser',y+tone,0.6)
# tick
tt=t(0.04); y=np.sin(2*np.pi*3200*tt)*np.exp(-tt*180)+rng.standard_normal(len(tt))*np.exp(-tt*400)*0.3; save('tick',y,0.6)
# spray hiss (short) for pump
tt=t(0.5); x=rng.standard_normal(len(tt)); y=(x-lp(x,0.25))*env(len(tt),0.05,0.5); save('spray',y,0.5)
