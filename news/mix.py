import numpy as np,soundfile as sf,json
v,R0=sf.read('vo.wav'); R=48000; J=json.load(open('say.json')); D=J[-1]['b']+2.4; N=int(D*R); vo=np.interp(np.arange(N)/R,np.arange(len(v))/R0,v,right=0)
rg=np.random.default_rng(1); t=np.arange(N)/R; bpm=104; b=60/bpm; mu=np.zeros((N,2))
f=lambda m:440*2**((m-69)/12); CH=[[45,52,57,60,64],[41,53,57,60,65],[48,52,55,60,67],[43,50,55,59,62]]
def add(x,s,l=.5,g=1):
    i=int(s*R); x=x[:max(0,N-i)]; mu[i:i+len(x),0]+=x*g*(1-l); mu[i:i+len(x),1]+=x*g*l
k=0; T=0
while T<D:
    ch=CH[(k//2)%4]; n=int(4*b*R*1.15); q=np.arange(n)/R; env=np.clip(q/.6,0,1)*np.clip((n/R-q)/.6,0,1)
    for i,m in enumerate(ch):
        for d in (-.06,.06): add(np.sin(2*np.pi*f(m+d)*q+i)*env,T,.5+d*4,.045)
    for j in range(8):
        m=ch[1+(j*3+k)%4]+12; q=np.arange(int(.5*R))/R; add(np.sin(2*np.pi*f(m)*q)*np.exp(-q*9)*np.clip(q*400,0,1),T+j*b/2,.3+.4*(j%2),.07)
    for j in range(4):
        q=np.arange(int(.22*R))/R; add(np.sin(2*np.pi*(52*q+22*(1-np.exp(-q*30))/30*3))*np.exp(-q*16),T+j*b,.5,.22 if j%2==0 else .12)
        q=np.arange(int(.05*R))/R; add(rg.normal(0,1,len(q))*np.exp(-q*110),T+(j+.5)*b,.6,.025)
    k+=1; T+=4*b
e=np.convolve(np.abs(vo),np.ones(4800)/4800,'same'); duck=1-.62*np.clip(e/.02,0,1); duck=np.convolve(duck,np.ones(9600)/9600,'same'); mu*=duck[:,None]*np.clip(t/1.0,0,1)[:,None]
fx=np.zeros((N,2)); S=[J[0]['a']]+[next(j['a'] for j in J if j['id'][0]==s) for s in '54321o']
for s in S:
    q=np.arange(int(.7*R))/R; w=rg.normal(0,1,len(q)); w=np.convolve(w,np.ones(24)/24,'same')*np.sin(np.pi*np.clip(q/.7,0,1))**2*.35; i=max(0,int((s-.6)*R)); fx[i:i+len(w)]+=w[:,None]
    q=np.arange(int(.9*R))/R; h=np.sin(2*np.pi*(46*q+3*(1-np.exp(-q*25))))*np.exp(-q*6)*.32; i=max(0,int((s-.12)*R)); fx[i:i+len(h)]+=h[:,None]
x=vo[:,None]*1.0+mu*.55+fx*.6; x/=max(1,np.abs(x).max()/.95); sf.write('song.wav',x,R,subtype='PCM_16')
