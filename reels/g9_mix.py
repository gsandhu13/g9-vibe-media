"""G9 reel mix. python3 g9_mix.py vo.wav vo_words.json music.wav out.wav [sfx.wav]   (all 48k; music/sfx as long as the reel)
Voice is always clearly on top: music sits 20 LU under it while anyone speaks and lifts only 5 dB in pauses of 0.9 s or more.
Prints the measured voice-over-music and voice-over-everything gaps. Exit 1 = too loud, don't use it."""
import sys,json
import numpy as np, soundfile as sf, pyloudnorm as pl
from scipy.signal import butter,sosfilt
SR=48000; UNDER=20.; LIFT=5.
def load(f,n):
    y,s=sf.read(f,dtype='float64',always_2d=True); assert s==SR,f+' must be 48k'; y=y.mean(1); return np.pad(y,(0,max(0,n-len(y))))[:n]
def main(vo,words,mus,out,sfx=None):
    n=max(len(sf.read(mus)[0]),len(sf.read(vo)[0])); v=load(vo,n); m=load(mus,n); x=load(sfx,n) if sfx else np.zeros(n)
    v=sosfilt(butter(2,80,'high',fs=SR,output='sos'),v)
    W=json.load(open(words)); on=np.zeros(n,bool); pe=None
    for w in W:
        a,b=int((w['s']-.12)*SR),int((w['e']+.2)*SR); on[max(0,a):b]=True
        if pe is not None and w['s']-pe<.9: on[int(pe*SR):max(0,a)+1]=True
        pe=w['e']
    k=pl.Meter(SR); L=lambda y:k.integrated_loudness(y)
    band=sosfilt(butter(2,[900,4200],'band',fs=SR,output='sos'),m); m=m-.45*band            # room for the words
    g=10**((L(v[on])-UNDER-L(m[on]))/20); tgt=np.where(on,1.,10**(LIFT/20))
    env=sosfilt(butter(1,1.6,fs=SR,output='sos'),tgt[::-1])[::-1]; env=np.minimum(env,np.where(on,1.12,9)); env=sosfilt(butter(1,12,fs=SR,output="sos"),env)
    m=m*g*env
    if sfx:                                                                               # hits stay under the voice too
        lim=np.where(on,.22,.5)*np.abs(v).max(); pk=np.abs(x).max()+1e-9; x=x*min(1,.5*np.abs(v).max()/pk); x=np.where(np.abs(x)>lim,np.sign(x)*(lim+.0*x),x)
    y=v+m+x; ln=-14-L(y); y=y*10**(ln/20); pk=np.abs(y).max()
    if pk>.84: y=.84*np.tanh(y/.84*1.0)/np.tanh(max(1,pk/.84)) if pk>1.6 else np.where(np.abs(y)>.7,np.sign(y)*(.7+.14*np.tanh((np.abs(y)-.7)/.14)),y)
    a=L(v[on])-L(m[on]); b=L(v[on])-L((m+x)[on]); rep=dict(voice_over_music_LU=round(a,1),voice_over_music_and_sfx_LU=round(b,1),final_LUFS=round(L(y),1),peak=round(float(np.abs(y).max()),2),ok=bool(a>=18 and b>=12))
    sf.write(out,y,SR); print(json.dumps(rep)); sys.exit(0 if rep['ok'] else 1)
if __name__=='__main__': main(*sys.argv[1:])
