import numpy as np, wave, sys
sr=44100; dur=48.0; n=int(sr*dur); t=np.arange(n)/sr
def hz(m): return 440*2**((m-69)/12)
chords=[(38,[50,57,62,66]),(45,[52,57,61,64]),(47,[54,59,62,66]),(43,[50,55,59,62])]
clen=4.0; out=np.zeros(n)
def env(tt,a,hold,r):
    e=np.zeros_like(tt); e=np.where(tt<a,0.5-0.5*np.cos(np.pi*tt/a),1.0)
    rel=(tt-hold); e=np.where(rel>0,np.clip(0.5+0.5*np.cos(np.pi*np.clip(rel/r,0,1)),0,1)*e,e); return e
k=0; start=0.0
rng=np.random.default_rng(7)
while start<dur:
    bass,notes=chords[k%4]; i0=int(start*sr); seg=min(n-i0,int((clen+2.0)*sr)); tt=np.arange(seg)/sr
    e=env(tt,1.4,clen,1.9)
    pad=np.zeros(seg)
    for m in notes:
        f=hz(m)
        for d in (-0.0016,0.0016):
            for h,a in ((1,1.0),(2,0.30),(3,0.12),(4,0.05)):
                pad+=a*np.sin(2*np.pi*f*(1+d)*h*tt+rng.uniform(0,6.28))
    pad*=e*0.05*(1+0.06*np.sin(2*np.pi*0.23*tt))
    b=np.sin(2*np.pi*hz(bass)*tt)+0.25*np.sin(2*np.pi*hz(bass)*2*tt); b*=e*0.16
    out[i0:i0+seg]+=pad+b
    # notas de piano suaves: uma por tempo (1 s), padrão ascendente/descendente
    pat=[notes[0]+12,notes[2]+12,notes[3]+12,notes[1]+12]
    for j,m in enumerate(pat):
        if start<4.0 and j<2: continue
        p0=int((start+j*1.0)*sr); L=min(n-p0,int(3.2*sr))
        if L<=0: continue
        pt=np.arange(L)/sr; f=hz(m)
        tone=sum(a*np.sin(2*np.pi*f*h*pt)*np.exp(-pt*(1.6+0.9*h)) for h,a in ((1,1.0),(2,0.45),(3,0.18),(4,0.08)))
        tone*=np.minimum(1,pt/0.012)*(0.085 if j else 0.10)
        out[p0:p0+L]+=tone
    start+=clen; k+=1
# reverberação simples
L=int(2.6*sr); ir=rng.standard_normal(L)*np.exp(-np.arange(L)/sr*2.4); ir[:int(0.02*sr)]*=0.2
N=1<<int(np.ceil(np.log2(n+L))); wet=np.fft.irfft(np.fft.rfft(out,N)*np.fft.rfft(ir,N),N)[:n]; wet/=np.abs(wet).max()+1e-9
mix=out/np.abs(out).max()*0.75+wet*0.33
# passa-baixo suave
F=np.fft.rfft(mix); fr=np.fft.rfftfreq(n,1/sr); F*=1/np.sqrt(1+(fr/4200)**4); F[fr<35]=0; mix=np.fft.irfft(F,n)
fi=int(2.0*sr); fo=int(4.0*sr); mix[:fi]*=np.linspace(0,1,fi)**2; mix[-fo:]*=np.linspace(1,0,fo)**2
mix=mix/np.abs(mix).max()*0.7
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
