import numpy as np, wave, sys
SR=44100; DUR=20.5; N=int(SR*DUR); t=np.arange(N)/SR
rng=np.random.default_rng(7)
BPM=78; B=60/BPM
D3=146.83
def st(n): return D3*2**(n/12)
# Hijaz on D: D Eb F# G A Bb C D
S={'D':0,'Eb':1,'F#':4,'G':5,'A':7,'Bb':8,'C':10,'D4':12,'Eb4':13,'D2':-12,'A2':-5}
mel=[('A',2),('Bb',1),('A',1),('G',1),('F#',1),('G',2),('A',3),(None,1),
     ('D4',2),('C',1),('Bb',1),('A',1.5),('Bb',.5),('A',1),('G',1),('F#',1),('Eb',1),('D',4)]
def contour(notes, start):
    f=np.full(N,np.nan); env=np.zeros(N); tt=start
    for n,d in notes:
        a=int(tt*SR); b=min(N,int((tt+d*B)*SR))
        if n: f[a:b]=st(S[n]); env[a:b]=1; 
        if n and b-a>2000: env[b-1500:b]*=np.linspace(1,0.55,1500)
        tt+=d*B
    # fill gaps with previous pitch, glide
    last=np.nan
    for i in range(0,N):
        if np.isnan(f[i]): f[i]=last if not np.isnan(last) else st(S['A'])
        last=f[i]
    logf=np.log(f); k=np.exp(-1/(0.045*SR)); y=np.empty(N); y[0]=logf[0]
    # one-pole smoothing (glide) via chunked recurrence
    for i in range(1,N): y[i]=k*y[i-1]+(1-k)*logf[i]
    ke=np.exp(-1/(0.06*SR)); e=np.empty(N); e[0]=0
    for i in range(1,N): e[i]=ke*e[i-1]+(1-ke)*env[i]
    return np.exp(y), e
def formant_gain(fr, forms):
    g=np.zeros_like(fr)
    for F,bw,amp in forms: g+=amp/np.sqrt((1-(fr/F)**2)**2+(fr*bw/F**2)**2)
    return g*(fr/200.0+1)**-1.2
AA=[(730,110,1.0),(1090,130,0.5),(2440,200,0.18),(3400,250,0.06)]
MM=[(260,80,1.0),(1000,200,0.04)]
def voice(f0, env, forms, seed, vib=0.35, detune=0.0, breath=0.006):
    r=np.random.default_rng(seed)
    vdepth=np.clip((t%7)/0.4,0,1)*vib  # simple
    vibr=2**((vdepth*np.sin(2*np.pi*(5.3+r.random()*0.6)*t+r.random()*6))/12)
    drift=2**((np.cumsum(r.normal(0,1,N))/SR*0.8 + detune)/12)
    f=f0*vibr*drift
    ph=2*np.pi*np.cumsum(f)/SR
    out=np.zeros(N); h=1
    while True:
        fr=f*h
        if fr.max()>5000: break
        out+=formant_gain(fr,forms)*np.sin(h*ph)
        h+=1
    out/=np.max(np.abs(out))+1e-9
    noise=r.normal(0,1,N); noise=np.convolve(noise,np.hanning(40)/20,'same')
    return (out+breath*noise)*env
lead_f,lead_e=contour(mel,0.6)
mix=np.zeros(N)
mix+=0.55*voice(lead_f,lead_e,AA,1)
# choir: unison detuned + octave below, entering after 6s
choir_in=np.clip((t-6)/2,0,1)
mix+=0.25*voice(lead_f,lead_e*choir_in,AA,2,detune=0.12)
mix+=0.25*voice(lead_f,lead_e*choir_in,AA,3,detune=-0.1)
mix+=0.3*voice(lead_f/2,lead_e*choir_in,AA,4,detune=0.05)
# drone humm D2 + A2
dr_env=np.clip(t/2.5,0,1)*np.clip((DUR-t)/2,0,1)
mix+=0.35*voice(np.full(N,st(S['D2'])),dr_env,MM,5,vib=0.05)
mix+=0.22*voice(np.full(N,st(S['A2'])),dr_env,MM,6,vib=0.05)
# daf from beat ~8
perc=np.zeros(N)
def dum(at,amp):
    a=int(at*SR)
    if a>=N: return
    L=int(0.5*SR); tt=np.arange(L)/SR
    s=np.sin(2*np.pi*(62+40*np.exp(-tt*30))*tt)*np.exp(-tt*9)
    s+=0.3*rng.normal(0,1,L)*np.exp(-tt*60)
    e=min(N,a+L); perc[a:e]+=amp*s[:e-a]
def tak(at,amp):
    a=int(at*SR)
    if a>=N: return
    L=int(0.35*SR); tt=np.arange(L)/SR
    n=rng.normal(0,1,L); n=np.diff(n,prepend=0)
    s=n*np.exp(-tt*45)*0.6 + np.diff(np.diff(rng.normal(0,1,L),prepend=0),prepend=0)*np.exp(-tt*9)*0.12
    e=min(N,a+L); perc[a:e]+=amp*s[:e-a]
start=0.6+8*B; beat=start
while beat<DUR-1.2:
    ramp=min(1,(beat-start)/3+0.4)
    dum(beat,0.9*ramp); tak(beat+B,0.5*ramp); tak(beat+1.5*B,0.3*ramp); dum(beat+2*B,0.6*ramp); tak(beat+3*B,0.5*ramp)
    beat+=4*B
dum(DUR-1.0,1.0)
mix=mix/np.max(np.abs(mix))*0.8 + perc/np.max(np.abs(perc))*0.45
fade=np.clip(t/0.3,0,1)*np.clip((DUR-t)/1.0,0,1)
mix*=fade; mix/=np.max(np.abs(mix))*1.05
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((mix*32767).astype(np.int16).tobytes()); w.close()
