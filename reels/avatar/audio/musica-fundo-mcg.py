# Música de fundo MCG v3: mais viva (120 bpm, pulsação, cordas em staccato), para vídeos de cerca de 20 s
import numpy as np, wave, sys
sr=44100; beat=0.5; clen=2.0
D=(38,[50,57,62,66]); A=(45,[52,57,61,64]); Bm=(47,[54,59,62,66]); G=(43,[50,55,59,62])
seq=[D,A,Bm,G,D,A,Bm,G]; final_at=len(seq)*clen; dur=final_at+6.0; n=int(sr*dur)
def hz(m): return 440*2**((m-69)/12)
def env(tt,a,hold,r):
    e=np.where(tt<a,0.5-0.5*np.cos(np.pi*tt/a),1.0); rel=tt-hold
    return np.where(rel>0,np.clip(0.5+0.5*np.cos(np.pi*np.clip(rel/r,0,1)),0,1)*e,e)
def add(buf,p0,x):
    L=min(len(x),n-p0)
    if L>0: buf[p0:p0+L]+=x[:L]
rng=np.random.default_rng(11); pad=np.zeros(n); stac=np.zeros(n); pno=np.zeros(n); mel=np.zeros(n); bas=np.zeros(n); kick=np.zeros(n); shk=np.zeros(n)
allch=seq+[D]
for k,(bass,notes) in enumerate(allch):
    last=(k==len(seq)); start=k*clen; hold=clen if not last else 3.2
    seg=int((hold+1.6)*sr); tt=np.arange(seg)/sr; e=env(tt,0.5,hold,1.5)
    p=np.zeros(seg)
    for m in notes+[notes[0]+12,notes[2]+12]:
        f=hz(m)
        for d in (-0.002,0.002):
            for h,a in ((1,1.0),(2,0.4),(3,0.2),(4,0.1),(5,0.05)):
                p+=a*np.sin(2*np.pi*f*(1+d)*h*tt+rng.uniform(0,6.28))
    add(pad,int(start*sr),p*e*0.03)
    b=np.sin(2*np.pi*hz(bass)*tt)+0.4*np.sin(2*np.pi*hz(bass)*2*tt)+0.15*np.sin(2*np.pi*hz(bass)*3*tt)
    add(bas,int(start*sr),b*e*0.2)
    if last:
        for m,a in ((notes[0]+12,0.16),(notes[3]+12,0.13),(notes[0]+24,0.10)):
            pt=np.arange(int(3.6*sr))/sr; f=hz(m)
            add(pno,int(start*sr),sum(x*np.sin(2*np.pi*f*h*pt)*np.exp(-pt*(1.1+0.6*h)) for h,x in ((1,1.0),(2,0.5),(3,0.22),(4,0.1)))*np.minimum(1,pt/0.008)*a)
        continue
    # cordas em staccato às colcheias
    order=[notes[0]+12,notes[2]+12,notes[1]+12,notes[2]+12,notes[3]+12,notes[2]+12,notes[1]+12,notes[2]+12]
    for j,m in enumerate(order):
        pt=np.arange(int(0.30*sr))/sr; f=hz(m)
        tone=sum(a*np.sin(2*np.pi*f*h*pt+rng.uniform(0,6.28)) for h,a in ((1,1.0),(2,0.6),(3,0.4),(4,0.25),(5,0.15),(6,0.08)))
        add(stac,int((start+j*0.25)*sr),tone*np.minimum(1,pt/0.012)*np.exp(-pt*11)*(0.05 if j%2==0 else 0.036))
    # piano: oitavas nos tempos
    for j in range(4):
        for m,a in ((notes[j%len(notes)]+12,0.10),)+(((notes[0],0.09),) if j==0 else ()):
            pt=np.arange(int(1.6*sr))/sr; f=hz(m)
            add(pno,int((start+j*beat)*sr),sum(x*np.sin(2*np.pi*f*h*pt)*np.exp(-pt*(2.0+1.0*h)) for h,x in ((1,1.0),(2,0.5),(3,0.25),(4,0.12),(5,0.06)))*np.minimum(1,pt/0.008)*a)
    # melodia: uma nota por acorde, a subir no 2.º ciclo
    m=[66,69,71,74][k%4]+(12 if k>=4 else 0) if k>=1 else None
    if m:
        pt=np.arange(int(2.3*sr))/sr; vib=1+0.005*np.sin(2*np.pi*5.2*pt)*np.minimum(1,pt/0.5); ph=2*np.pi*np.cumsum(hz(m)*vib)/sr
        add(mel,int(start*sr),sum(a*np.sin(h*ph) for h,a in ((1,1.0),(2,0.5),(3,0.3),(4,0.15),(5,0.08)))*env(pt,0.25,1.7,0.55)*0.035)
# pulsação: bombo suave em cada tempo e «shaker» nos contratempos
kt=np.arange(int(0.22*sr))/sr; kf=45+70*np.exp(-kt*28); kw=np.sin(2*np.pi*np.cumsum(kf)/sr)*np.exp(-kt*16)
st=np.arange(int(0.07*sr))/sr
for i in range(int(final_at/beat)+1):
    tb=i*beat
    if tb>=1.0: add(kick,int(tb*sr),kw*(0.55 if i%4==0 else 0.42))
    if 4.0<=tb<final_at:
        nz=rng.standard_normal(len(st)); nz=np.diff(np.concatenate([[0],nz])); add(shk,int((tb+0.25)*sr),nz*np.exp(-st*60)*0.035)
t=np.arange(n)/sr; build=np.clip((t-1.5)/12.5,0,1)
out=pad*(0.8+0.35*build)+stac*(0.45+0.85*build)+pno*(0.8+0.4*build)+mel*(0.3+0.9*build)+bas*(0.85+0.3*build)+kick*(0.6+0.5*build)+shk*build
L=int(2.2*sr); ir=rng.standard_normal(L)*np.exp(-np.arange(L)/sr*2.8); ir[:int(0.02*sr)]*=0.2
N=1<<int(np.ceil(np.log2(n+L))); wet=np.fft.irfft(np.fft.rfft(out,N)*np.fft.rfft(ir,N),N)[:n]; wet/=np.abs(wet).max()+1e-9
mix=out/np.abs(out).max()*0.8+wet*0.26
F=np.fft.rfft(mix); fr=np.fft.rfftfreq(n,1/sr); F*=1/np.sqrt(1+(fr/7500)**4); F[fr<32]=0; mix=np.fft.irfft(F,n)
fi=int(0.8*sr); fo=int(2.5*sr); mix[:fi]*=np.linspace(0,1,fi)**2; mix[-fo:]*=np.linspace(1,0,fo)**2
mix=np.tanh(mix/np.abs(mix).max()*1.15)*0.72
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
