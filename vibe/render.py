import sys,math,subprocess,numpy as np,cv2,cairocffi as cairo,art
from PIL import Image,ImageDraw,ImageFont
from lines import load
cv2.setNumThreads(1)
W,H,FPS,DUR=1920,1080,30,236.6
SW,SH,M=1200,640,20; OY=70           # scene box, world strip, vertical offset
SC=[('hills',0.4,9.5),('mailbox',12.6,18.2),('cement',19.1,25),('cup',26.1,31.5),('house',32.6,38.2),('road',39.2,45.6),('lantern',47.1,53.5),('sign',57.4,63),
('heart',64,67),('poles',67.6,73.5),('guitar',76.5,86),('city',87.3,96),('sign',100.5,106),('car',107.1,112.8),('road',113.7,120),('lantern',121.6,127),('moon',128,133),
('sign',134.6,138.2),('poles',141.7,148),('guitar',150.8,160.5),('car',161.8,165),('dog',165.2,168.2),('door',168.4,171.3),('hug',171.5,175.8),('lantern',176,181),('moon',182.3,186.2),
('heart',186.5,188.8),('road',188.9,192.3),('cup',192.7,195.7),('door',195.8,199.5),('lantern',200.9,206),('house',207.4,213)]
N=len(SC); F='node_modules/@expo-google-fonts/fraunces/'
def font(w,s): return ImageFont.truetype(F+w,s)
MED,LIT='500Medium_Italic/Fraunces_500Medium_Italic.ttf','500Medium/Fraunces_500Medium.ttf'
CREAM=np.array([205,232,246],np.float32)/255; AMB=(70,170,255)
ez=lambda x:(lambda x:x*x*(3-2*x))(min(1,max(0,x)))
# paths
P=[]
for n,_,_ in SC:
    p=getattr(art,n)(); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; P.append((p,d))
strip=np.zeros((SH,SW*N+2*M),np.uint8)
surf=[None]*N; done=[0.]*N
def at(i,s): p,d=P[i]; return np.array([np.interp(s,d,p[:,0]),np.interp(s,d,p[:,1])])
def draw_to(i,frac):
    p,d=P[i]; s=frac*d[-1]
    if s<=done[i]: return
    if surf[i] is None:
        surf[i]=cairo.ImageSurface(cairo.FORMAT_A8,SW+2*M,SH)
    c=cairo.Context(surf[i]); c.set_line_width(6.5); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(*(at(i,done[i])+[M,0]))
    for k in np.where((d>done[i])&(d<s))[0]: c.line_to(p[k,0]+M,p[k,1])
    c.line_to(*(at(i,s)+[M,0])); c.stroke(); surf[i].flush(); done[i]=s
    a=np.frombuffer(surf[i].get_data(),np.uint8).reshape(SH,surf[i].get_stride())[:,:SW+2*M]
    r=strip[:,i*SW:i*SW+SW+2*M]; cv2.max(r,a,r)
# static background
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
v=np.clip(1-((xx-W/2)**2/(1500**2)+(yy-H*.4)**2/(1000**2)),.25,1)
bg=np.stack([52*v+10,31*v+6,20*v+4],2)
rng=np.random.default_rng(9); bg+=rng.normal(0,1.3,(H,W,1))
for _ in range(90):
    x,y=rng.integers(0,W),rng.integers(0,430); cv2.circle(bg,(int(x),int(y)),1,(130,140,135) if rng.random()<.3 else (90,95,90),-1)
BG=np.clip(bg,0,255).astype(np.uint8)
edge=np.clip(np.minimum(np.arange(W),W-1-np.arange(W))/420,0,1); edge=(255*(.06+.94*edge**1.3)).astype(np.uint8); EDGE=np.repeat(edge[None],SH,0)
def sprite(r,col):
    g=np.mgrid[-r:r,-r:r].astype(np.float32); q=np.clip(1-np.hypot(*g)/r,0,1)**2.4
    return (q[...,None]*np.array(col,np.float32))
GB=sprite(400,(38,120,215)); GT=sprite(34,(90,190,255))
def add(fr,sp,cx,cy,a):
    r=sp.shape[0]//2; x,y=int(cx)-r,int(cy)-r; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+2*r),min(H,y+2*r)
    if x1<=x0 or y1<=y0 or a<=.01: return
    s=cv2.convertScaleAbs(sp[y0-y:y1-y,x0-x:x1-x],alpha=a); fr[y0:y1,x0:x1]=cv2.add(fr[y0:y1,x0:x1],s)
# text
def mask(t,f):
    b=f.getbbox(t); im=Image.new('L',(b[2]+24,f.size*2)); ImageDraw.Draw(im).text((12,f.size//4),t,font=f,fill=255); return np.array(im)
def put(fr,m,x,y,a,col):
    if a<=.01: return
    h,w=m.shape; x,y=int(x),int(y); r=fr[y:y+h,x:x+w].astype(np.uint16); k=(m[:r.shape[0],:r.shape[1],None]*(a)).astype(np.uint16)
    fr[y:y+h,x:x+w]=((r*(255-k)+np.array(col,np.uint16)*k)//255).astype(np.uint8)
LN=[]
raw=load()
for j,l in enumerate(raw):
    if j==0: continue
    sz=80; f=font(MED,sz); sp=f.getlength(' '); wd=[f.getlength(w[0]) for w in l]
    wid=lambda a,b: sum(wd[a:b])+sp*(b-a-1)
    rows=[(0,len(l))]
    if wid(0,len(l))>1450:
        k=min(range(1,len(l)),key=lambda k:abs(wid(0,k)-wid(k,len(l)))-(170 if l[k-1][0][-1] in ',.' else 0)); rows=[(0,k),(k,len(l))]
    ws=[]
    for ri,(a,b) in enumerate(rows):
        x=(W-wid(a,b))/2; y=(832 if len(rows)==1 else 782+ri*104)-sz//4
        for w,k in zip(l[a:b],wd[a:b]): ws.append((mask(w[0],f),x-12,y,w[1],w[2])); x+=k+sp
    s=l[0][1]; nx=raw[j+1][0][1] if j+1<len(raw) else 1e9
    LN.append((s,min(nx-.12,l[-1][2]+1.6),ws))
def center(t,w,s): m=mask(t,font(w,s)); return m,(W-m.shape[1])/2
C1=center('G9 Media presents',MED,54); C2=center('Porch Light Burning',LIT,128); C3=center('G9 Media',LIT,120)
E1=center('Porch Light Burning',LIT,92); E2=center('Created and produced by G9 Media',MED,54)
lg=cv2.imread('logo.png',-1); lh=122; lg=cv2.resize(lg,(int(lg.shape[1]*lh/lg.shape[0]),lh),interpolation=cv2.INTER_AREA)
LA=lg[...,3:].astype(np.float32)/255; LC=lg[...,:3].astype(np.float32)*LA
fade=lambda t,a,b,i=.6,o=.6: ez((t-a)/i)*ez((b-t)/o)
def cam(t):
    x=SW/2
    for i,(n,s,e) in enumerate(SC):
        if i==0: x=SW/2+ (t*4 if t<20 else 48)
        elif t>s-.7:
            k=ez((t-s+.7)/1.7); x=x*(1-k)+(i*SW+SW/2+min(60,(t-s)*5)-20)*k
        else: break
    return x
def frame(t,ink=True):
    for i,(n,s,e) in enumerate(SC):
        if t<s: break
        if done[i]<P[i][1][-1]: draw_to(i,min(1,.06*ez((t-s)/.3)+.94*(lambda x:x+.12*math.sin(2*math.pi*x)/6.283*-1)(min(1,(t-s)/(e-s)))))
    fr=BG.copy(); cx=cam(t); left=cx-W/2+M; tip=None
    for i,(n,s,e) in enumerate(SC):
        if abs(i*SW+SW/2-cx)>2000: continue
        if n in art.GLOW and t>e-2.8:
            gx,gy,a=art.GLOW[n]; fl=.92+.05*math.sin(t*7.3)+.03*math.sin(t*17.1)
            d=abs(i*SW+gx-cx)/W; add(fr,GB,i*SW+gx+M-left,gy+OY,a*fl*ez((t-e+2.8)/1.8)*max(0,1-d*1.3))
        if s<=t<e: tip=(i,done[i])
    c=cv2.warpAffine(strip[:,max(0,int(left)-2):max(0,int(left)-2)+W+6],np.float32([[1,0,max(0,int(left)-2)-left],[0,1,0]]),(W,SH),flags=cv2.INTER_LINEAR)
    c=cv2.multiply(c,EDGE,scale=1/255)
    r=fr[OY:OY+SH]; r[:]=cv2.add(r,cv2.merge([cv2.convertScaleAbs(c,alpha=float(k)) for k in CREAM]))
    if tip:
        q=at(*tip); add(fr,GT,tip[0]*SW+q[0]+M-left,q[1]+OY,1)
    for s,e,ws in LN:
        if s-.1<=t<=e:
            out=ez((e-t)/.22)
            for m,x,y,a,b in ws:
                k=ez((t-a+.04)/.16)
                if k>0:
                    h=ez((b+.25-t)/.35); col=[int(CREAM[z]*255*(1-h)+AMB[z]*h) for z in range(3)]
                    put(fr,m,x,y+(1-k)*14,k*out,col)
    put(fr,C1[0],C1[1],770,fade(t,1,4.4),(205,232,246)); put(fr,C2[0],C2[1],770,fade(t,4.7,9.9),(205,232,246)); put(fr,C3[0],C3[1],780,fade(t,10.35,12.5,.2,.4),AMB)
    put(fr,E1[0],E1[1],745,fade(t,214.5,235.6,1,1),(205,232,246)); put(fr,E2[0],E2[1],890,fade(t,215.6,235.6,1,1),AMB)
    y,x=44,W-56-lg.shape[1]; r=fr[y:y+lh,x:x+lg.shape[1]]; r[:]=(r*(1-LA)+LC).astype(np.uint8)
    f=min(ez(t/.8),ez((DUR-t)/1.5))
    return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for t in map(float,sys.argv[2:]): cv2.imwrite(f'st_{t:06.1f}.jpg',frame(t))
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','19','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(frame(k/FPS).tobytes())
        p.stdin.close(); p.wait()
