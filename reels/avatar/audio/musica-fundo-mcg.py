import numpy as np, wave, sys
sr=44100; clen=4.0
D=(38,[50,57,62,66]); A=(45,[52,57,61,64]); Bm=(47,[54,59,62,66]); G=(43,[50,55,59,62])
seq=[D,A,Bm,G]*3+[D]; dur=len(seq)*clen; n=int(sr*dur)
def hz(m): return 440*2**((m-69)/12)
def env(tt,a,hold,r):
    e=np.where(tt<a,0.5-0.5*np.cos(np.pi*tt/a),1.0); rel=tt-hold
    return np.where(rel>0,np.clip(0.5+0.5*np.cos(np.pi*np.clip(rel/r,0,1)),0,1)*e,e)
rng=np.random.default_rng(7); pad=np.zeros(n); strg=np.zeros(n); pno=np.zeros(n); mel=np.zeros(n); bas=np.zeros(n)
# melodia lenta (duas notas por acorde), sobe no 2.º e 3.º ciclos
melo={0:[66,69],1:[64,69],2:[66,71],3:[67,71]}
for k,(bass,notes) in enumerate(seq):
    start=k*clen; i0=int(start*sr); seg=min(n-i0,int((clen+2.0)*sr)); tt=np.arange(seg)/sr; e=env(tt,1.3,clen,1.9)
    p=np.zeros(seg); s=np.zeros(seg)
    for m in notes:
        f=hz(m)
        for d in (-0.0016,0.0016):
            for h,a in ((1,1.0),(2,0.30),(3,0.12),(4,0.05)):
                p+=a*np.sin(2*np.pi*f*(1+d)*h*tt+rng.uniform(0,6.28))
        # cordas uma oitava acima, com vibrato
        f2=hz(m+12); vib=1+0.004*np.sin(2*np.pi*5.2*tt+rng.uniform(0,6.28))
        ph=2*np.pi*np.cumsum(f2*vib)/sr
        for h,a in ((1,1.0),(2,0.55),(3,0.35),(4,0.20),(5,0.10)):
            s+=a*np.sin(h*ph+rng.uniform(0,6.28))
    pad[i0:i0+seg]+=p*e*0.05
    strg[i0:i0+seg]+=s*e*0.022
    b=np.sin(2*np.pi*hz(bass)*tt)+0.35*np.sin(2*np.pi*hz(bass)*2*tt)+0.12*np.sin(2*np.pi*hz(bass)*3*tt)
    bas[i0:i0+seg]+=b*e*0.17
    last=(k==len(seq)-1)
    pat=[notes[0]+12,notes[2]+12,notes[3]+12,notes[1]+12] if not last else [notes[0]+12,notes[3]+12]
    for j,m in enumerate(pat):
        if k==0 and j<2: continue
        for mm,amp in ((m,0.10),)+(((notes[0],0.07),) if j==0 else ()):
            p0=int((start+j*1.0)*sr); L=min(n-p0,int(3.4*sr))
            if L<=0: continue
            pt=np.arange(L)/sr; f=hz(mm)
            tone=sum(a*np.sin(2*np.pi*f*h*pt)*np.exp(-pt*(1.4+0.8*h)) for h,a in ((1,1.0),(2,0.5),(3,0.22),(4,0.10),(5,0.05)))
            pno[p0:p0+L]+=tone*np.minimum(1,pt/0.010)*amp
    if k>=2 and not last:
        for j,m in enumerate(melo[k%4]):
            m2=m+(12 if k>=8 else 0)
            p0=int((start+j*2.0)*sr); L=min(n-p0,int(2.6*sr)); pt=np.arange(L)/sr
            vib=1+0.005*np.sin(2*np.pi*5.0*pt)*np.minimum(1,pt/0.6); ph=2*np.pi*np.cumsum(hz(m2)*vib)/sr
            tone=sum(a*np.sin(h*ph) for h,a in ((1,1.0),(2,0.45),(3,0.28),(4,0.14),(5,0.07)))
            mel[p0:p0+L]+=tone*env(pt,0.35,1.9,0.7)*0.035
t=np.arange(n)/sr
build=np.clip((t-6)/22,0,1)                    # cresce dos 6 aos 28 s
out=pad*(0.9+0.2*build)+strg*(0.15+1.0*build)+pno*(0.9+0.35*build)+mel*(0.5+0.7*build)+bas*(0.85+0.3*build)
L=int(2.8*sr); ir=rng.standard_normal(L)*np.exp(-np.arange(L)/sr*2.2); ir[:int(0.02*sr)]*=0.2
N=1<<int(np.ceil(np.log2(n+L))); wet=np.fft.irfft(np.fft.rfft(out,N)*np.fft.rfft(ir,N),N)[:n]; wet/=np.abs(wet).max()+1e-9
mix=out/np.abs(out).max()*0.75+wet*0.34
F=np.fft.rfft(mix); fr=np.fft.rfftfreq(n,1/sr); F*=1/np.sqrt(1+(fr/5200)**4); F[fr<35]=0; mix=np.fft.irfft(F,n)
fi=int(1.5*sr); fo=int(5.0*sr); mix[:fi]*=np.linspace(0,1,fi)**2; mix[-fo:]*=np.linspace(1,0,fo)**2
mix=mix/np.abs(mix).max()*0.7
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
