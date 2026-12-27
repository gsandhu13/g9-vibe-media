"""G9 cinematic story style: painted anime look, one story in several shots, camera always moving, light that breathes with the beat,
words that light up as sung. The same song file renders 16:9 (full video) and 9:16 (snippet): set VERT=1.
Layers are premultiplied BGRA painted ONCE; each frame only moves them (parallax), so a full song renders quickly."""
import os,sys,math,subprocess,json,wave,numpy as np,cv2,cairocffi as C
from PIL import Image,ImageDraw,ImageFont
cv2.setNumThreads(1)
VERT=os.environ.get('VERT')=='1'
W,H=(1080,1920) if VERT else (1920,1080)
FPS=30; PAD=.14; LW,LH=int(W*(1+2*PAD)),int(H*(1+2*PAD)); PX,PY=(LW-W)//2,(LH-H)//2
HERE=os.path.dirname(os.path.abspath(__file__))
hx=lambda h:tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
bgr=lambda h:tuple(int(h[i:i+2],16) for i in (4,2,0))
def ez(x): x=min(1,max(0,x)); return x*x*(3-2*x)
fade=lambda t,a,b,i=.5,o=.5: ez((t-a)/i)*ez((b-t)/o)
# ---------- painting (coordinates are screen pixels; the layer has a hidden margin around the screen) ----------
def new():
    s=C.ImageSurface(C.FORMAT_ARGB32,LW,LH); c=C.Context(s); c.translate(PX,PY); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); return s,c
def arr(s): s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(LH,LW,4).copy()
def col(c,h,a=1): c.set_source_rgba(*hx(h),a)
def poly(c,pts,h,a=1): c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); col(c,h,a); c.fill()
def lin(c,x0,y0,x1,y1,stops):
    g=C.LinearGradient(x0,y0,x1,y1); [g.add_color_stop_rgba(p,*hx(h),a) for p,h,a in stops]; c.set_source(g)
def rad(c,x,y,r,h,a=1):
    g=C.RadialGradient(x,y,0,x,y,r)
    for k in range(9): q=k/8; g.add_color_stop_rgba(q,*hx(h),a*(1-q)**2.2)
    c.set_source(g); c.arc(x,y,r,0,7); c.fill()
def sky(stops):
    """stops: [(0..1 down the screen, hex)...]"""
    y=np.linspace(-PY/H,1+PY/H,LH); p=[s[0] for s in stops]; k=np.stack([np.interp(y,p,[bgr(s[1])[i] for s in stops]) for i in range(3)],1)
    im=np.repeat(k[:,None],LW,1)+np.random.default_rng(1).normal(0,1.1,(LH,LW,1)); a=np.full((LH,LW,4),255,np.uint8); a[...,:3]=np.clip(im,0,255); return a
def stars(n=420,seed=3,ymax=.75,milky=True):
    r=np.random.default_rng(seed); im=np.zeros((LH,LW,3),np.uint8)
    if milky:
        q=(LH//4,LW//4); f=sum(cv2.resize(r.random((max(2,int(q[0]/s)),max(2,int(q[1]/s)))).astype(np.float32),q[::-1],interpolation=cv2.INTER_CUBIC)*w for s,w in ((60,.5),(25,.3),(9,.2)))
        yy,xx=np.mgrid[0:q[0],0:q[1]]; d=((xx/q[1]-.5)*.75+(yy/q[0]-.36)*.9); b=np.clip(np.exp(-(d/.13)**2)*(f*1.7-.35),0,1)
        b=cv2.resize(b.astype(np.float32),(LW,LH),interpolation=cv2.INTER_CUBIC); im=np.clip(b[...,None]*np.array([150,95,120]),0,255).astype(np.uint8)
        for _ in range(n*4):
            x,y=r.integers(0,LW),r.integers(0,LH)
            if r.random()<b[y,x]*1.6: im[y,x]=r.integers(130,240)
    for _ in range(n):
        x,y=int(r.integers(0,LW)),int(r.integers(0,int(LH*ymax))); v=int(r.integers(110,255)); cv2.circle(im,(x,y),int(r.random()<.16)+1,(v,v,int(v*.9)),-1,cv2.LINE_AA)
    return im   # additive layer (3 channels)
def cloud(cx,cy,w,h,seed=0,light=(-.55,-.8),tones=('5b4a86','a06b9c','f0a58f','ffe2b8')):
    """one painted cumulus: puffs with cel-shaded light. tones: shadow, mid, light, rim"""
    r=np.random.default_rng(seed); Z=np.full((LH,LW),-1e3,np.float32); NX=np.zeros((LH,LW),np.float32); NY=NX.copy()
    n=int(44+w/16)
    for k in range(n):
        u=r.uniform(-1,1); top=(1-abs(u)**1.7)*(.55+.45*r.random()); rr=h*(.08+.17*r.random()**1.5)*(1.2-abs(u)*.6)
        x=cx+u*w/2+PX; y=cy-top*h*.72*r.random()**.45+PY
        for j in range(8):
            a=r.uniform(0,6.28); q=rr*(1 if j==0 else r.uniform(.28,.55)); X=x+(0 if j==0 else math.cos(a)*rr*.86); Y=y+(0 if j==0 else math.sin(a)*rr*.8-rr*.1)
            x0,x1,y0,y1=int(max(0,X-q)),int(min(LW,X+q+1)),int(max(0,Y-q)),int(min(LH,Y+q+1))
            if x1<=x0 or y1<=y0: continue
            yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); dx,dy=(xx-X)/q,(yy-Y)/q; d=1-dx*dx-dy*dy; z=np.where(d>0,np.sqrt(np.maximum(d,0))*q,-1e3); m=z>Z[y0:y1,x0:x1]
            for A,B in ((Z,z),(NX,dx),(NY,dy)): A[y0:y1,x0:x1][m]=B[m]
    on=(Z>-900).astype(np.float32); base=np.clip((cy+PY+h*.10-np.arange(LH))/(h*.34),0,1)[:,None]; al=cv2.GaussianBlur(on,(0,0),1.3)*base
    g=max(3,h*.022); w_=cv2.GaussianBlur(on,(0,0),g)+1e-3; NX=cv2.GaussianBlur(NX*on,(0,0),g)/w_; NY=cv2.GaussianBlur(NY*on,(0,0),g)/w_; nz=cv2.resize(r.normal(0,1,(LH//14,LW//14)).astype(np.float32),(LW,LH),interpolation=cv2.INTER_CUBIC); l=NX*light[0]+NY*light[1]+np.clip((cy+PY-np.arange(LH))/h,0,1)[:,None]*.35
    l=np.clip((l+.45)/1.45+nz*.022,0,1); st=lambda v,e:(lambda q:q*q*(3-2*q))(np.clip((v-e+.09)/.18,0,1))[...,None]; T=[np.array(bgr(x),np.float32) for x in tones]
    c=T[0]+(T[1]-T[0])*st(l,.30); c=c+(T[2]-c)*st(l,.55)*.95; c=c+(T[3]-c)*st(l,.80)
    out=np.zeros((LH,LW,4),np.uint8); out[...,:3]=c*al[...,None]; out[...,3]=al*255; return out
def over(*ls):
    a=ls[0].copy()
    for b in ls[1:]: comp(a,b)
    return a
def comp(dst,src):
    k=cv2.merge([255-src[...,3]]*dst.shape[2]); s=src if dst.shape[2]==4 else src[...,:3]; cv2.add(cv2.multiply(dst,k,scale=1/255),s,dst); return dst
def ridge(c,y,amp,h,seed,step=60,h2=None,trees=0):
    r=np.random.default_rng(seed); ph=r.uniform(0,6.28,3); f=lambda x:y+amp*(.6*math.sin(x/430+ph[0])+.3*math.sin(x/190+ph[1])+.1*math.sin(x/70+ph[2]))
    c.move_to(-PX,H+PY); [c.line_to(x,f(x)) for x in range(-PX,W+PX+20,12)]; c.line_to(W+PX,H+PY); c.close_path()
    lin(c,0,y-amp,0,y+amp+360,[(0,h,1),(1,h2 or h,1)]); c.fill(); col(c,h)
    for _ in range(trees):
        x=r.uniform(-PX,W+PX); t=r.uniform(26,62); b=f(x)+6
        for k in range(4): w=t*(.16+.10*k); yy=b-t*(1-.24*k); c.move_to(x,yy-t*.22); c.line_to(x-w,yy+t*.2); c.line_to(x+w,yy+t*.2); c.close_path(); c.fill()
    return f
def grass(c,y,h,n,seed,colr,colr2,flowers=None):
    r=np.random.default_rng(seed); c.rectangle(-PX,y,W+2*PX,H+PY-y); lin(c,0,y,0,H+PY,[(0,colr,1),(1,colr2,1)]); c.fill()
    for _ in range(n):
        x=r.uniform(-PX,W+PX); d=r.random()**1.6; yy=y+d*(H+PY-y); l=h*(.5+.7*r.random())*(1+d*1.4); b=r.uniform(-.45,.45)*l
        c.move_to(x-2.2-d*3,yy+8); c.curve_to(x,yy-l*.5,x+b*.4,yy-l*.8,x+b,yy-l); c.curve_to(x+b*.5,yy-l*.6,x+4,yy-l*.4,x+2.2+d*3,yy+8); c.close_path(); col(c,colr if r.random()<.62 else colr2); c.fill()
        if flowers and r.random()<.05: c.arc(x+b,yy-l,3+4*d,0,7); col(c,flowers[r.integers(len(flowers))]); c.fill()
def tree(c,x,y,s,h,h2,seed=0,rim=None):
    r=np.random.default_rng(seed)
    def br(x,y,a,l,w,d):
        X,Y=x+math.cos(a)*l,y+math.sin(a)*l; c.move_to(x,y); c.curve_to(x+math.cos(a+.2)*l*.4,y+math.sin(a+.2)*l*.4,X-math.cos(a)*l*.3,Y-math.sin(a)*l*.3,X,Y); c.set_line_width(w); col(c,h); c.stroke()
        if d==0: tips.append((X,Y)); return
        for k in (-1,1): br(X,Y,a+k*r.uniform(.28,.62),l*r.uniform(.66,.8),w*.62,d-1)
    tips=[]; br(x,y,-1.57+r.uniform(-.08,.08),s*.36,s*.075,4)
    for pas,cc,o in ((1,h,0),(.86,h2,-.03)):
        for X,Y in tips:
            for _ in range(26): c.arc(X+r.normal(0,s*.062)+o*s,Y+r.normal(0,s*.048)+o*s,s*r.uniform(.010,.034)*pas,0,7); col(c,cc,.96); c.fill()
    if rim:
        for X,Y in tips:
            if r.random()<.5: [(c.arc(X-s*.05+r.normal(0,s*.03),Y-s*.06+r.normal(0,s*.02),s*.007,0,7),col(c,rim,.55),c.fill()) for _ in range(5)]
def house(c,x,y,s,wall='4a4468',dark='352f52',roof='2a2545',light='ffb95e',door=True):
    """farmhouse with a deep porch; x,y = middle of the porch floor, s = width"""
    u=s/600; P=lambda *p:[(x+a*u,y+b*u) for a,b in p]
    poly(c,P((-250,0),(-250,-235),(250,-235),(250,0)),wall)
    for k in range(15): c.move_to(x-250*u,y-(12+k*15)*u); c.line_to(x+250*u,y-(12+k*15)*u); c.set_line_width(1.6*u); col(c,dark,.55); c.stroke()
    poly(c,P((-280,-225),(0,-420),(280,-225)),roof); poly(c,P((-215,-235),(0,-385),(215,-235)),wall); poly(c,P((-42,-255),(-42,-325),(42,-325),(42,-255)),light); poly(c,P((-3,-255),(-3,-325),(3,-325),(3,-255)),dark); poly(c,P((-42,-287),(42,-287),(42,-293),(-42,-293)),dark)
    poly(c,P((-180,-300),(-180,-440),(-130,-440),(-130,-340)),dark)
    lin(c,0,y-190*u,0,y,[(0,light,.62),(1,light,.12)]); c.rectangle(x-246*u,y-180*u,492*u,180*u); c.fill()
    if door:
        poly(c,P((-50,0),(-50,-158),(50,-158),(50,0)),dark); poly(c,P((-40,0),(-40,-148),(40,-148),(40,0)),light)
    for a in (-190,115): poly(c,P((a,-55),(a,-140),(a+78,-140),(a+78,-55)),dark); poly(c,P((a+6,-61),(a+6,-134),(a+72,-134),(a+72,-61)),light); poly(c,P((a+36,-61),(a+36,-134),(a+42,-134),(a+42,-61)),dark)
    poly(c,P((-330,-182),(-275,-232),(275,-232),(330,-182)),roof); poly(c,P((-330,-182),(330,-182),(330,-172),(-330,-172)),dark)
    for a in (-312,-118,106,300): poly(c,P((a,0),(a,-174),(a+12,-174),(a+12,0)),'8a7a98')
    for a,b in ((-312,-118),(118,312)):
        poly(c,P((a,-52),(b,-52),(b,-45),(a,-45)),'8a7a98')
        for k in range(1,12): xx=a+(b-a)*k/12; poly(c,P((xx,-45),(xx+4,-45),(xx+4,0),(xx,0)),'75678a')
    poly(c,P((-335,0),(335,0),(335,16),(-335,16)),'8a7a98'); [poly(c,P((-70-k*10,16+k*16),(70+k*10,16+k*16),(70+k*10,30+k*16),(-70-k*10,30+k*16)),('75678a','675a7d')[k%2]) for k in range(3)]
def lamp(u_x,u_y): return (u_x,u_y)
def person(c,x,y,h,coat='2c2947',pants='1f1c36',hair='17142b',skin='c98f78',rim='ffc173',side=1,bag=None,hat=None,long=False,arm=0,face=False):
    """standing figure seen from behind; y = feet, h = height; side = which side the light is on (1 right, -1 left)"""
    u=h/100; c.save(); c.translate(x,y); c.scale(u*side,u)
    def sh(path,hh,r=True):
        path(); col(c,hh); c.fill_preserve(); c.save(); c.clip(); c.translate(-1.5,.5); path(); c.set_line_width(1.7); 
        if r: col(c,rim,.85); c.stroke()
        else: c.new_path()
        c.restore(); c.new_path()
    def leg(s):
        def p(): c.move_to(s*1,-50); c.line_to(s*9.5,-50); c.curve_to(s*9,-30,s*8,-14,s*8,-3); c.line_to(s*10,0); c.line_to(s*2.2,0); c.curve_to(s*2.4,-20,s*1,-34,s*1,-50); c.close_path()
        sh(p,pants,s>0)
    leg(-1); leg(1)
    def body(): c.move_to(-5,-85); c.curve_to(-13,-83,-14.5,-79,-14,-70); c.curve_to(-13,-60,-12,-54,-12,-46); c.line_to(12,-46); c.curve_to(12,-54,13,-60,14,-70); c.curve_to(14.5,-79,13,-83,5,-85); c.close_path()
    def armp(s,k):
        def p():
            c.move_to(s*9,-83); c.curve_to(s*15,-81,s*17,-72,s*(17.5+k*7),-62-k*4); c.curve_to(s*18,-55,s*(17+k*12),-50-k*16,s*(15.5+k*14),-45-k*22); c.line_to(s*(12+k*13),-46-k*24); c.curve_to(s*12.5,-56,s*12,-66,s*9.5,-74); c.close_path()
        return p
    sh(armp(-1,0),coat,False); sh(body,coat); sh(armp(1,arm),coat)
    c.move_to(0,-82); c.curve_to(.8,-70,.4,-60,0,-47); c.set_line_width(.6); col(c,'000000',.22); c.stroke()
    c.rectangle(-2.7,-89,5.4,6); col(c,skin); c.fill()
    def head(): c.move_to(0,-101.5); c.curve_to(6.8,-101.5,8,-95,6.4,-90); c.curve_to(5,-86.8,2.5,-86.2,0,-86.2); c.curve_to(-2.5,-86.2,-5,-86.8,-6.4,-90); c.curve_to(-8,-95,-6.8,-101.5,0,-101.5); c.close_path()
    def lg(): c.move_to(0,-101.5); c.curve_to(7.2,-101.5,8.2,-95,7.6,-88); c.curve_to(8.6,-82,9,-76,6.8,-70.5); c.curve_to(3,-68,-2,-67.5,-6.8,-70); c.curve_to(-9,-76,-8.6,-82,-7.6,-88); c.curve_to(-8.2,-95,-7.2,-101.5,0,-101.5); c.close_path()
    sh(lg if long else head,hair)
    if long:
        for q in (-4,-1.2,2,4.6): c.move_to(q*.7,-98); c.curve_to(q*1.3,-90,q*1.25,-80,q*1.05,-71.5); c.set_line_width(.45); col(c,rim,.16); c.stroke()
    if hat:
        def ht(): c.move_to(-7,-95.5); c.curve_to(-6.6,-104.5,6.6,-104.5,7,-95.5); c.close_path()
        def br(): c.move_to(-12.5,-94.6); c.curve_to(-6,-97.6,6,-97.6,12.5,-94.6); c.curve_to(6,-92.8,-6,-92.8,-12.5,-94.6); c.close_path()
        sh(ht,hat); sh(br,hat)
    if bag:
        def bg(): c.move_to(12,-42); c.line_to(27,-42); c.curve_to(29,-34,28,-28,26.5,-26); c.line_to(13,-26); c.curve_to(11,-31,11,-37,12,-42); c.close_path()
        c.move_to(15,-42); c.curve_to(15,-48,23,-48,23,-42); c.set_line_width(1.2); col(c,bag); c.stroke(); sh(bg,bag)
    c.restore()
def city(c,y,seed,h,h2,win,n=26,hmin=120,hmax=520,lit=.4,x0=None,x1=None):
    r=np.random.default_rng(seed); x=-PX if x0 is None else x0; x1=W+PX if x1 is None else x1
    while x<x1:
        w=r.uniform(60,150); t=r.uniform(hmin,hmax); c.rectangle(x,y-t,w,t+PY+H); lin(c,0,y-t,0,y,[(0,h,1),(1,h2,1)]); c.fill()
        if r.random()<.35: c.rectangle(x+w*.45,y-t-38,4,40); col(c,h); c.fill()
        for a in range(int(w//17)-1):
            for b in range(int(t//24)-1):
                if r.random()<lit: c.rectangle(x+11+a*17,y-t+14+b*24,8,12); col(c,win[r.integers(len(win))],r.uniform(.5,1)); c.fill()
        x+=w+r.uniform(-6,14)
def silhouette(arr_layer,h):  # recolour any layer (haze, night version)
    o=arr_layer.copy(); a=o[...,3:].astype(np.float32)/255; o[...,:3]=np.array(bgr(h))*a; return o
def soft(a,s): return cv2.resize(cv2.GaussianBlur(cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),max(.6,s/4)),(LW,LH),interpolation=cv2.INTER_LINEAR)
# ---------- light, frame work ----------
_sp={}
def glow(fr,x,y,r,h,a):
    r=int(r); r=r if r<24 else int(round(r/8)*8) if r<200 else int(round(r/20)*20); k=(r,h)   # rounded sizes keep the cache small
    if len(_sp)>60 and k not in _sp: _sp.clear()
    if a<=.01 or r<2: return
    if k not in _sp:
        g=np.hypot(*np.mgrid[-128:128,-128:128])/128; q=np.clip(1-g,0,1)**2.3; _sp[k]=cv2.resize((q[...,None]*np.array(bgr(h))).astype(np.float32),(2*r,2*r),interpolation=cv2.INTER_CUBIC)
    s=_sp[k]; x,y=int(x)-r,int(y)-r; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+2*r),min(H,y+2*r)
    if x1<=x0 or y1<=y0: return
    fr[y0:y1,x0:x1]=cv2.add(fr[y0:y1,x0:x1],cv2.convertScaleAbs(s[y0-y:y1-y,x0-x:x1-x],alpha=a))
class Cam:
    """camera at one moment: z zoom about (fx,fy), dx/dy pan in px. depth 0 = far sky, 1 = subject, >1 = close foreground"""
    def __init__(s,z=1,dx=0,dy=0,fx=None,fy=None,rot=0): s.z,s.dx,s.dy,s.fx,s.fy,s.rot=z,dx,dy,W/2 if fx is None else fx,H/2 if fy is None else fy,rot
    def m(s,d):
        z=1+(s.z-1)*d; return z,s.fx+(-s.fx)*z-s.dx*d, s.fy+(-s.fy)*z-s.dy*d
    def pt(s,x,y,d=1): z,a,b=s.m(d); return x*z+a,y*z+b
    def warp(s,im,d):
        z,a,b=s.m(d); return cv2.warpAffine(im,np.float32([[z,0,a-PX*z],[0,z,b-PY*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    def put(s,fr,im,d,a=1,ox=0):
        z,A,b=s.m(d); w=cv2.warpAffine(im,np.float32([[z,0,A-PX*z+ox],[0,z,b-PY*z]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        if im.shape[2]==3: cv2.add(fr,w if a>=1 else cv2.convertScaleAbs(w,alpha=a),fr); return
        if a<1: w=cv2.convertScaleAbs(w,alpha=a)
        comp(fr,w)
def spin(im,ang,cx,cy): return cv2.warpAffine(im,cv2.getRotationMatrix2D((cx+PX,cy+PY),ang,1),(LW,LH),flags=cv2.INTER_LINEAR)
def motes(fr,t,n,h,seed=5,size=5,rise=14,a=.8,y0=.45,y1=1.0):
    r=np.random.default_rng(seed)
    for _ in range(n):
        x,y,p,q=r.random(4); X=(x*W+26*math.sin(t*(.3+p*.5)+p*9))%W; Y=H*(y0+(y1-y0)*((y-t*rise*(.4+q)/H/(y1-y0))%1)); glow(fr,X,Y,int(size*(1+int(q*3))*3),h,a*max(0,math.sin(t*(.8+q)+p*20))**2)
def rain(fr,t,n=170,h='9fb6e8',a=.35,seed=2):
    r=np.random.default_rng(seed); o=np.zeros((H//2,W//2,3),np.uint8)
    for _ in range(n): x,y,v=r.random(3); l=22+26*v; Y=((y+t*(1.1+v*.7))%1.1)*H/2; X=x*W/2*1.1-Y*.12; cv2.line(o,(int(X),int(Y)),(int(X-l*.12),int(Y+l)),bgr(h),1,cv2.LINE_AA)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(o,(W,H)),alpha=a),fr)
_v=None
def grade(fr,energy=0,bloom=.32,tint=(1,1,1)):
    global _v
    if _v is None:
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=1-.42*np.clip(np.hypot((xx-W/2)/(W*.78),(yy-H*.48)/(H*.72))-.35,0,1)**1.5; _v=cv2.merge([(v*255).astype(np.uint8)]*3)
    s=cv2.resize(fr,(W//8,H//8),interpolation=cv2.INTER_AREA); s=cv2.subtract(s,(105,105,105,0)); s=cv2.GaussianBlur(s,(0,0),7); fr=cv2.add(fr,cv2.convertScaleAbs(cv2.resize(s,(W,H)),alpha=bloom+.38*energy)); return cv2.multiply(fr,_v,scale=1/255)
# ---------- music ----------
class Music:
    """level(t) 0..1 loudness, kick(t) 0..1 low-end hits: use them for glow, zoom punch, particles. Never for whole-screen flashing."""
    def __init__(s,wav='song.wav'):
        w=wave.open(wav); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,w.getnchannels()).mean(1)/32768; r=w.getframerate(); n=r//FPS; m=len(x)//n; e=np.sqrt((x[:m*n].reshape(m,n)**2).mean(1)); 
        k=int(r/160); lo=np.convolve(x,np.ones(k)/k,'same'); b=np.sqrt((lo[:m*n].reshape(m,n)**2).mean(1)); on=np.maximum(0,np.diff(b,prepend=b[0])); on/=np.percentile(on,98)+1e-9; o=np.zeros(m); v=0
        for i in range(m): v=max(min(1,on[i]),v*.82); o[i]=v
        s.e=np.clip(np.convolve(e,np.ones(5)/5,'same')/np.percentile(e,97),0,1); s.k=o
    def level(s,t): return float(s.e[min(len(s.e)-1,max(0,int(t*FPS)))])
    def kick(s,t): return float(s.k[min(len(s.k)-1,max(0,int(t*FPS)))])
# ---------- words ----------
_f={}
def font(n,s):
    if (n,s) not in _f: _f[n,s]=ImageFont.truetype(f'{HERE}/fonts/{n}.ttf',s)
    return _f[n,s]
_m={}
def mask(t,f):
    k=(t,id(f))
    if k not in _m:
        b=f.getbbox(t); im=Image.new('L',(b[2]+80,int(f.size*1.5)+80)); ImageDraw.Draw(im).text((40,40),t,font=f,fill=255); m=np.array(im); sh=np.clip(cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(0,0),9).astype(np.float32)*1.15,0,255).astype(np.uint8); _m[k]=(m,sh)
    return _m[k]
def text(fr,t,f,x,y,h,a=1,anchor='m',scale=1,shadow=.8,gl=0):
    """anchor m = centred on x; y = top of the text box"""
    if a<=.01: return
    m,s=mask(t,f); 
    if abs(scale-1)>.004: m,s=[cv2.resize(q,None,fx=scale,fy=scale,interpolation=cv2.INTER_LINEAR) for q in (m,s)]
    w=m.shape[1]; x=int(x-w/2 if anchor=='m' else x-40); y=int(y-40-(m.shape[0]-m.shape[0]/scale)/2); x0,y0=max(0,x),max(0,y); x1,y1=min(W,x+w),min(H,y+m.shape[0])
    if x1<=x0 or y1<=y0: return
    m,s=m[y0-y:y1-y,x0-x:x1-x],s[y0-y:y1-y,x0-x:x1-x]; r=fr[y0:y1,x0:x1].astype(np.float32); k=s[...,None]/255*a*shadow; r*=1-k
    if gl: r+=s[...,None]/255*np.array(bgr(h))*gl*a
    k=m[...,None]/255*a; r=r*(1-k)+np.array(bgr(h))*k; fr[y0:y1,x0:x1]=np.clip(r,0,255)
class Lyrics:
    """L = lines of [word,start,end] (lines.load()). Words arrive as sung, the sung word glows. fix the first line's start by hand."""
    def __init__(s,L,y=None,size=None,fnt='story',base='fff3df',hot='ffc35a',maxw=.86,skip=(0,)):
        size=size or (104 if VERT else 88); y=y or (H*.40 if VERT else H*.885); s.b,s.h=base,hot; s.L=[]
        for j,l in enumerate(L):
            if j in skip: continue
            z=size; lim=W*maxw
            while True:
                f=font(fnt,z); sp=f.getlength(' ')*1.2; wd=[f.getlength(w[0]) for w in l]; rows=[[]]; c=0
                for i,d in enumerate(wd):
                    if rows[-1] and c+sp+d>lim: rows.append([]); c=0
                    c+=d+(sp if rows[-1] else 0); rows[-1].append(i)
                if len(rows)<=(3 if VERT else 2): break
                z-=4
            if len(rows)>1:   # balance the rows
                n=len(rows); best=None
                import itertools
                for cut in itertools.combinations(range(1,len(l)),n-1):
                    q=[0,*cut,len(l)]; ws=[sum(wd[a:b])+sp*(b-a-1) for a,b in zip(q,q[1:])]
                    if max(ws)<=lim and (best is None or max(ws)-min(ws)<best[0]): best=(max(ws)-min(ws),q)
                if best: rows=[list(range(a,b)) for a,b in zip(best[1],best[1][1:])]
            it=[]; lh=z*1.16
            for ri,r in enumerate(rows):
                x=(W-sum(wd[i] for i in r)-sp*(len(r)-1))/2; yy=y+(ri-(len(rows)-1)/2)*lh-z*.6
                for i in r: it.append((l[i][0],x+wd[i]/2,yy,l[i][1],l[i][2])); x+=wd[i]+sp
            nx=L[j+1][0][1] if j+1<len(L) else 1e9; s.L.append((l[0][1],min(nx-.1,l[-1][2]+1.2),f,it))
    def draw(s,fr,t,pulse=0):
        for a,b,f,it in s.L:
            if a-.1<=t<=b:
                o=ez((b-t)/.2)
                for w,x,y,p,q in it:
                    k=ez((t-p+.05)/.15)
                    if k>0: on=ez((q+.22-t)/.3); text(fr,w,f,x,y+(1-k)*26,s.h if on>.5 else s.b,k*o,scale=1+.03*on*ez((t-p+.05)/.12),gl=.28*on)
_lg=cv2.imread(HERE+'/logo.png',-1)
def logo(fr):
    global _lg
    h=150 if VERT else 122
    if _lg.shape[0]!=h: _lg=cv2.resize(_lg,(int(_lg.shape[1]*h/_lg.shape[0]),h),interpolation=cv2.INTER_AREA)
    y,x=(190,W-40-_lg.shape[1]) if VERT else (44,W-56-_lg.shape[1]); r=fr[y:y+h,x:x+_lg.shape[1]]; a=_lg[...,3:]/255; r[:]=(r*(1-a)+_lg[...,:3]*a).astype(np.uint8)
def cta(fr,t,s,title,where='g9 vibe on YouTube'):
    """end card for snippets: song name + where to hear it"""
    k=ez((t-s)/.6)
    if k<=0: return
    fr[:]=cv2.convertScaleAbs(fr,alpha=1-.42*k); d=(1-k)*40; f=font('title',116)
    while f.getlength(title)>W*.86: f=font('title',f.size-4)
    text(fr,'NEW SONG OUT NOW',font('punch',64),W/2,H*.335+d,'ffc35a',k); text(fr,title,f,W/2,H*.39+d,'fff3df',k)
    p=1+.02*math.sin((t-s)*5); q=ez((t-s-.35)/.5); w,h=int(760*p),int(132*p); x,y=W//2-w//2,int(H*.50)-h//2+int(66)
    if q>0:
        o=fr.copy(); r=h//2; cv2.rectangle(o,(x+r,y),(x+w-r,y+h),(30,30,225),-1); [cv2.circle(o,(X,y+r),r,(30,30,225),-1,cv2.LINE_AA) for X in (x+r,x+w-r)]; tx=x+82; cv2.fillPoly(o,[np.array([(tx-17,y+r-26),(tx-17,y+r+26),(tx+28,y+r)])],(255,255,255),cv2.LINE_AA); cv2.addWeighted(o,q,fr,1-q,0,fr); text(fr,'Watch the full song',font('title',58),W/2+42,y+r-40,'ffffff',q,shadow=0)
    text(fr,where,font('story',56),W/2,H*.50+170,'fff3df',ez((t-s-.6)/.5))
# ---------- render ----------
def main(frame,start=0,end=None,argv=sys.argv):
    """python3 song.py still t1 t2 ... | python3 song.py out.mp4   (2 processes; sound from song.wav)"""
    if argv[1]=='still':
        for t in map(float,argv[2:]): cv2.imwrite(f"st{'v' if VERT else ''}_{t:06.1f}.jpg",frame(t))
        return
    if argv[1]=='part':
        a,b,out=int(argv[2]),int(argv[3]),argv[4]; p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf',os.environ.get('CRF','19'),'-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(frame(k/FPS).tobytes())
        p.stdin.close(); sys.exit(p.wait())
    out=argv[1]; a,b=round(start*FPS),round(end*FPS); m=(a+b)//2; T=out[:-4]; ps=[subprocess.Popen([sys.executable,argv[0],'part',str(x),str(y),f'{T}.{i}.mp4']) for i,(x,y) in enumerate(((a,m),(m,b)))]
    assert all(p.wait()==0 for p in ps); open(T+'.txt','w').write(''.join(f"file '{os.path.abspath(T)}.{i}.mp4'\n" for i in (0,1))); d=(b-a)/FPS
    af=f'atrim={start}:{end},asetpts=PTS-STARTPTS,afade=t=in:d=0.12,afade=t=out:st={d-1.4}:d=1.4,loudnorm=I=-14:TP=-1.5'
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i',T+'.txt','-i','song.wav','-map','0:v','-map','1:a','-c:v','copy','-af',af,'-ar','48000','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',out])
