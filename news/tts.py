import json,re,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
from script import S
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin'); R=24000; out=[np.zeros(int(.5*R),np.float32)]; T=.5; J=[]
for s in S:
    id,cap,say=s[0],s[1],s[-1]; parts_c=re.split(r'(?<=[.?!:])\s+',cap); parts_s=re.split(r'(?<=[.?!:])\s+',say); assert len(parts_c)==len(parts_s),id
    a,_=k.create(say,voice='af_heart',speed=1.06,lang='en-us'); a=np.asarray(a,np.float32); e=np.abs(a)>.012; i=np.where(e)[0]; a=a[max(0,i[0]-900):i[-1]+2400]
    a=a*(.09/np.sqrt((a[np.abs(a)>.01]**2).mean())); d=len(a)/R
    # sentence starts from the pauses: silence runs nearest to the expected place
    q=np.array([len(p) for p in parts_s],float); c=np.r_[0,np.cumsum(q)]/q.sum()*d; m=np.convolve(np.abs(a),np.ones(480)/480,'same'); cuts=[0]
    for x in c[1:-1]:
        w0,w1=int(max(0,x-1.2)*R),int(min(d,x+1.2)*R); z=m[w0:w1]<.004; best=None; j=0
        while j<len(z):
            if z[j]:
                b=j
                while j<len(z) and z[j]: j+=1
                L=j-b; sc=L-abs((w0+(b+j)/2)/R-x)*1500
                if best is None or sc>best[0]: best=(sc,(w0+j)/R)
            j+=1
        cuts.append(best[1] if best else x)
    cuts.append(d); sub=[]
    for p,x,y in zip(parts_c,cuts,cuts[1:]):
        w=p.split(); n=max(1,round(len(p)/44)); L=sum(len(z)+1 for z in w); acc=0; ch=[[]]; 
        for z in w:
            if acc>=L*len(ch)/n and len(ch)<n: ch.append([])
            ch[-1].append(z); acc+=len(z)+1
        acc=0
        for z in ch: l=len(' '.join(z))+1; sub.append((' '.join(z),T+x+(y-x)*acc/L,T+x+(y-x)*(acc+l)/L)); acc+=l
    J.append(dict(id=id,a=T,b=T+d,sub=sub)); out.append(a); g=.75 if id in('i3','5w','4w','3w','2w','1w') else .22; out.append(np.zeros(int(g*R),np.float32)); T+=d+g
sf.write('vo.wav',np.concatenate(out),R); json.dump(J,open('say.json','w'),indent=0); print(round(T,1),[ (j['id'],round(j['a'],1)) for j in J])
