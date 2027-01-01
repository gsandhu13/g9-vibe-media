"""Reusable parts for 'painted sea indoors' stories: stylised moving waves with foam (`wav`), big curling breaker (`curl`), small live sea for windows/walls (`mini`,`inset`), full painted sea view (`OV`),
ragged paint masks (`ragged`,`through`), painted-on-twos texture (`boil`), cardboard moon, broom palm, sofa, paint can, roller, snowy window, brick building, radiator, desk lamp, paint fish, whale, paper plane, snow cars, seagull."""
from winter import *
from country import shadowe,pool
import country
V=lambda a,b:b if VERT else a
cx=W/2
SEA=('7fe3d6','35c3c8','149bb8','0d6f9e','0a4a7c'); DAY=[(0,'1a93c4'),(.30,'52c6d8'),(.52,'b9ecdc'),(.66,'fff0c2'),(1,'ffe0a0')]; EVE=[(0,'1b2f7c'),(.3,'3f5fb4'),(.5,'8fa6dc'),(.64,'ffd9b8'),(1,'ffc79a')]
FOAM='f6fff8'
HIM=dict(top='ffb52e',top2='d98a1e',leg='34508c',leg2='26396b',hair='1e1420',skin='b9805f'); HER=dict(top='f4503f',top2='c23434',leg='d39a78',leg2='b87f60',hair='33191f',skin='d39a78')
def P16(p): return np.int32([(a*16,b*16) for a,b in p])
def wav(fr,t,y,bot,cols=SEA,amp=40,n=5,L=260,seed=0,sp=1,foam=FOAM,x0=0,x1=None,i0=0,tilt=0):
    """n rows of pointed, hand-drawn waves from y down to bot; cols far -> near"""
    h,w=fr.shape[:2]; x1=w if x1 is None else x1; st=max(4,int(w/130)); xs=np.arange(x0-st,x1+2*st,st).astype(float); u_=max(.4,w/1920)
    for i in range(i0,n):
        q=i/max(1,n-1); yy=y+(bot-y)*q**1.3; Li=L*(.35+1.35*q); A=amp*(.18+1.1*q); d=1 if (i+seed)%2 else .7; u=xs/Li*math.pi+i*1.9+seed-t*sp*(.9-.3*q)*d
        c1=(1-np.abs(np.sin(u)))**1.5; c2=.4*(1-np.abs(np.sin(u*.53+1.3*i+t*sp*.35)))**1.5; cr=c1*(.72+.28*np.sin(xs/Li*1.1+i+t*.7))+c2; Y=yy-A*cr+A*.25*math.sin(t*1.3+i*1.7)+tilt*(xs-w/2)
        k=q*(len(cols)-1); a=int(min(len(cols)-2,k)); cc=mix(cols[a],cols[a+1],k-a); cv2.fillPoly(fr,[P16([(xs[0],h*2),*zip(xs,Y),(xs[-1],h*2)])],bgr(cc),cv2.LINE_AA,4)
        lt=mix(cc,cols[0],.38)
        for o,th,al in ((.62,.10,1),(1.05,.06,1),(1.7,.05,1)): cv2.fillPoly(fr,[P16([*zip(xs,Y+A*o),*zip(xs[::-1],(Y+A*o+A*th*(.2+1.4*cr))[::-1])])],bgr(mix(cc,lt,.9 if o<1 else .55)),cv2.LINE_AA,4)
        cv2.fillPoly(fr,[P16([*zip(xs,Y-1),*zip(xs[::-1],(Y+1.6*u_+A*.30*np.clip(c1,0,1)**1.3)[::-1])])],bgr(foam),cv2.LINE_AA,4)
_bt=None
def boil(fr,t,m=None,a=7):
    """brush texture that changes 8 times a second, like a hand-painted film"""
    global _bt
    if _bt is None:
        r=np.random.default_rng(3); _bt=[]
        for k in range(3):
            n=cv2.resize(r.normal(0,1,(H//7,W//70)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)+.5*cv2.resize(r.normal(0,1,(H//3,W//30)).astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); _bt.append((cv2.merge([np.clip(n*a,0,40).astype(np.uint8)]*3),cv2.merge([np.clip(-n*a,0,40).astype(np.uint8)]*3)))
    p,n=_bt[int(t*8)%3]; cv2.add(fr,p,fr); cv2.subtract(fr,n,fr)
def suncirc(fr,x,y,r,t,h='ffe14a',rays=True,e=0):
    glow(fr,x,y,int(r*3.2),'ffd45a',.38+.15*e)
    if rays:
        for k in range(14): a=k/14*6.283+t*.12; l=r*(1.32+.14*math.sin(t*3+k*2)); w=.055; p=[(x+math.cos(a-w)*r*1.13,y+math.sin(a-w)*r*1.13),(x+math.cos(a+w)*r*1.13,y+math.sin(a+w)*r*1.13),(x+math.cos(a+w*.5)*l,y+math.sin(a+w*.5)*l),(x+math.cos(a-w*.5)*l,y+math.sin(a-w*.5)*l)]; cv2.fillPoly(fr,[P16(p)],bgr('fff0a0'),cv2.LINE_AA,4)
    cv2.circle(fr,(int(x*16),int(y*16)),int(r*16),bgr(h),-1,cv2.LINE_AA,4); cv2.ellipse(fr,(int((x-r*.1)*16),int((y-r*.12)*16)),(int(r*.74*16),int(r*.7*16)),0,0,360,bgr(mix(h,'ffffff',.35)),-1,cv2.LINE_AA,4)
_Y={}
def YY(k,fn):
    if k not in _Y: _Y[k]=fn()
    return _Y[k]
def OV(fr,cm,t,p,hy,sun=None,st=DAY,cols=SEA,amp=46,n=5,bot=None,cl=True,L=260,e=0,sp=1,stars_=False,i0=0,clt=('7fc4d8','c9ece4','fff4dc','ffffff')):
    """painted sky, sun, clouds and live sea over the whole frame. p = cache prefix"""
    k=hy/H/.66; cm.put(fr,YY(p+'sky',lambda:sky([(min(1,a*k),h) for a,h in st])),.04)
    if stars_: cm.put(fr,YY(p+'st',lambda:stars(260,8,.5,milky=False)),.05)
    if sun: x,y=cm.pt(sun[0],sun[1],.12); suncirc(fr,x,y,sun[2],t,e=e)
    if cl: cm.put(fr,YY(p+'cl',lambda:over(cloud(W*.14,hy-S*.01,W*.5,S*.24,31,tones=clt),cloud(W*.92,hy,W*.46,S*.20,33,tones=clt))),.15,ox=6*math.sin(t*.3)+t*3%40)
    x,y=cm.pt(0,hy,.4); wav(fr,t,y,bot or H*1.02,cols,amp,n,L,sp=sp,i0=i0)
    if sun: x,_=cm.pt(sun[0],0,.12); glitter(fr,t,x,y+8,min(H,y+S*.30),S*.05,S*.22,'fff6c0',90,.6)
def mini(w,h,t,hz=.5,sun=(.7,.24,.13),st=DAY,amp=.06,n=4,palm=False,cols=SEA,sp=1,seed=0):
    w,h=max(4,int(w)),max(4,int(h)); ys=np.linspace(0,1/hz*.66,h); im=np.stack([np.interp(ys,[a for a,_ in st],[bgr(q)[i] for _,q in st]) for i in range(3)],1); fr=np.repeat(im[:,None],w,1).astype(np.uint8).copy()
    if sun: r=max(2,int(h*sun[2])); X,Y_=int(w*sun[0]),int(h*sun[1]); cv2.circle(fr,(X,Y_),int(r*1.35),bgr('fff0b0'),-1,cv2.LINE_AA); cv2.circle(fr,(X,Y_),r,bgr('ffe14a'),-1,cv2.LINE_AA)
    wav(fr,t,h*hz,h*1.02,cols,h*amp,n,max(30,h*.34),seed=seed,sp=sp)
    return fr
def inset(fr,im,x,y,a=1):
    x,y=int(round(x)),int(round(y)); h,w=im.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or a<=0: return
    s=im[y0-y:y1-y,x0-x:x1-x]; r=fr[y0:y1,x0:x1]; fr[y0:y1,x0:x1]=s if a>=1 else cv2.addWeighted(s,a,r,1-a,0)
def through(fr,top,m):
    """show picture `top` on fr where mask m (0..255, one channel, W x H)"""
    k=cv2.merge([m]*3); return cv2.add(cv2.multiply(fr,255-k,scale=1/255),cv2.multiply(top,k,scale=1/255))
def ragged(x0,y0,x1,y1,seed=1,rag=.05):
    """LH x LW mask of a wall area painted with a wide brush: uneven stroke ends left and right, drips below"""
    r=np.random.default_rng(seed); m=np.zeros((LH,LW),np.uint8); hh=S*.072; y=y0
    while y<y1:
        a,b=x0+r.uniform(-1,1)*S*rag,x1+r.uniform(-1,1)*S*rag; yy=min(y+hh*1.25,y1); dy=r.uniform(-.006,.006)*S; cv2.fillPoly(m,[P16([(a+PX,y+PY),(b+PX,y+dy+PY),(b+PX+r.uniform(-.02,.02)*S,yy+dy+PY),(a+PX+r.uniform(-.02,.02)*S,yy+PY)])],255,cv2.LINE_AA,4)
        for X in (a,b):
            for _ in range(6): q=y+r.random()*(yy-y); l=r.uniform(.01,.05)*S; cv2.line(m,(int(X-l+PX),int(q+PY)),(int(X+l+PX),int(q+PY)),255,int(S*r.uniform(.003,.010)),cv2.LINE_AA)
        y+=hh
    return m
def warpm(cm,m,d): z,a,b=cm.m(d); return cv2.warpAffine(m,np.float32([[z,0,a-PX*z],[0,z,b-PY*z]]),(W,H),flags=cv2.INTER_LINEAR)
def bz(a,b,c,d,n=14): return [((1-s)**3*a[0]+3*(1-s)**2*s*b[0]+3*(1-s)*s*s*c[0]+s**3*d[0],(1-s)**3*a[1]+3*(1-s)**2*s*b[1]+3*(1-s)*s*s*c[1]+s**3*d[1]) for s in [k/n for k in range(n+1)]]
def curl(c,t,cols=SEA,k=1,reach=1):
    """big breaking wave, height 100, foot on y=0, rolling to the right; reach 0..1 = how far the lip has thrown over"""
    r=np.random.default_rng(5); w=1.6*math.sin(t*2.3); tip=(44+22*reach+w,-62+18*reach)
    top=bz((-170,8),(-110,2),(-68,-34),(-36,-70))+bz((-36,-70),(-16,-97),(14,-107),(40,-93+2*w))[1:]+bz((40,-93+2*w),(56,-84),(tip[0]+4,tip[1]-18),tip,10)[1:]
    inn=bz(tip,(tip[0]-7,tip[1]-12),(44,-66),(28,-64),8)[1:]+bz((28,-64),(2,-58),(-8,-26),(10,-9),12)[1:]+bz((10,-9),(24,2),(60,5),(120,7),10)[1:]
    c.move_to(*top[0]); [c.line_to(*p) for p in top[1:]+inn]; c.curve_to(90,12,60,13,34,15); c.line_to(0,26); c.line_to(-60,48); c.line_to(-170,48); c.close_path(); g=C.LinearGradient(-60,-100,60,50); [g.add_color_stop_rgba(a,*hx(h),1) for a,h in ((0,cols[2]),(.35,cols[2]),(.7,cols[3]),(1,cols[4]))]; c.set_source(g); c.fill()
    # hollow face: light comes through the lip
    a=bz((36,-80),(6,-84),(-30,-36),(4,-6),14); b=bz((10,-9),(-8,-26),(2,-58),(28,-64),14); c.move_to(*a[0]); [c.line_to(*p) for p in a[1:]+b]; c.curve_to(40,-68,tip[0]-8,tip[1]-14,tip[0],tip[1]); c.curve_to(tip[0]+2,tip[1]-16,54,-80,36,-80); c.close_path(); lin(c,0,-85,0,0,[(0,cols[0],1),(.5,cols[1],1),(1,cols[2],1)]); c.fill()
    for j in range(4): q=j/4; p=bz((34-5*j,-78+3.2*j),(4-2*j+8*q,-82+8*q),(-26+8*q,-34),(8+10*q,-6+3*q),14); c.move_to(*p[0]); [c.line_to(*z) for z in p[1:]]; c.set_line_width(1.5); col(c,FOAM,.42); c.stroke()
    for j in range(7):   # brush strokes running up the back
        q=(j+.5+((t*.5)%1))/7.5; p=bz((-165+70*q,14+10*q),(-104+34*q,8+6*q),(-62+20*q,-26+12*q),(-32+10*q,-66+14*q),16); s0=int(16*max(0,.1+.1*math.sin(j*9))); c.move_to(*p[s0]); [c.line_to(*z) for z in p[s0+1:]]; c.set_line_width(2.6-1.2*q); col(c,(cols[1],cols[0],FOAM)[j%3],.55); c.stroke()
    ed=top[9:]; col(c,FOAM)
    c.move_to(*ed[0]); [c.line_to(*p) for p in ed[1:]]; c.set_line_width(3.2); c.stroke()
    for i,p in enumerate(ed):
        q=i/(len(ed)-1)
        for _ in range(3): a,b,z=r.random(3); rr=(1.6+6.0*q*(.4+.6*z))*(1+.16*math.sin(t*7+i*2+a*9)); c.arc(p[0]+(a-.5)*9*q+2*q,p[1]+(b-.5)*8*q+2.5*q,rr,0,7); c.fill()
    for i in range(16):   # claws of spray falling from the lip
        a,b,z=r.random(3); g=(t*(1.1+.6*z)+a)%1; c.arc(tip[0]-6+20*b+16*g,tip[1]-6+10*a+70*g*g-14*g,(2.6-1.7*g)*(.6+z),0,7); col(c,FOAM,1-g*.6); c.fill()
    for i in range(26): a,b,z=r.random(3); c.arc(6+a*100,2-5*abs(math.sin(t*3+i))*(1-a)+b*5,(3+6*z)*(1-.5*a)*(1+.15*math.sin(t*8+i)),0,7); col(c,FOAM,.95); c.fill()
def breaker(fr,cm,d,x,y,h,t,cols=SEA,flip=False,reach=1,a=1):
    X,Y=cm.pt(x,y,d); z=1+(cm.z-1)*d; u=h*z/100; dyn(fr,X,Y-h*z*.42,h*z*3.5,h*z*1.75,lambda c:(c.translate(0,h*z*.42),c.scale(-u if flip else u,u),curl(c,t,cols,reach=reach)),a=a)
def spray(fr,t,x,y,r,n=40,seed=3,h=FOAM,sz=6,up=1):
    q=np.random.default_rng(seed)
    for _ in range(n):
        a,b,z,p=q.random(4); g=(t*(.7+.5*z)+p)%1; X=x+(a-.5)*2*r*(.5+g); Y=y-up*r*(1.5*g*(1.1+b)-2.2*g*g); cv2.circle(fr,(int(X*16),int(Y*16)),int(max(1,sz*(1-.6*g)*(.4+z))*16),bgr(h),-1,cv2.LINE_AA,4)
# ---------- cardboard, tape, paint ----------
def cmoon(c,r,strings=0,tape=True,face=True):
    """crescent cut from a cardboard box, opening to the right, centre 0,0"""
    def p(k=0): c.new_path(); c.arc(0,0,r-k,math.radians(52),math.radians(308)); a=math.radians(308); c.curve_to(r*.02+k,-r*.50,r*.02+k,r*.50,(r-k)*math.cos(math.radians(52)),(r-k)*math.sin(math.radians(52))); c.close_path()
    for s in range(strings): x=(-.45,.42)[s]*r; c.move_to(x,-r*(.86 if s==0 else .80)); c.line_to(x,-r*9); c.set_line_width(max(1.5,r*.012)); col(c,'f4ead8',.8); c.stroke()
    c.save(); c.translate(r*.045,r*.045); p(); col(c,'8a5f38'); c.fill(); c.restore(); p(); lin(c,-r,-r,r*.6,r,[(0,'f0cf94',1),(1,'cf9f62',1)]); c.fill_preserve(); c.save(); c.clip()
    for k in range(-12,13): c.move_to(-r,k*r*.085); c.line_to(r,k*r*.085+r*.03); c.set_line_width(r*.012); col(c,'a87a46',.28); c.stroke()
    c.restore(); c.new_path(); p(r*.05); c.set_line_width(r*.016); c.set_dash([r*.05,r*.04]); col(c,'9a6b3a',.55); c.stroke(); c.set_dash([])
    if tape: c.save(); c.translate(-r*.66,-r*.34); c.rotate(-.7); c.rectangle(-r*.20,-r*.055,r*.40,r*.11); col(c,'fff6dc',.75); c.fill(); c.restore(); c.save(); c.translate(-r*.5,r*.62); c.rotate(.9); c.rectangle(-r*.16,-r*.05,r*.32,r*.10); col(c,'fff6dc',.7); c.fill(); c.restore()
    if face:
        c.move_to(-r*.42,-r*.10); c.curve_to(-r*.36,-r*.02,-r*.26,-r*.02,-r*.20,-r*.10); c.set_line_width(r*.035); col(c,'5a3a22'); c.stroke(); c.move_to(-r*.30,r*.28); c.curve_to(-r*.20,r*.36,-r*.10,r*.34,-r*.04,r*.24); c.stroke(); c.arc(-r*.50,r*.14,r*.085,0,7); col(c,'f08a6a',.5); c.fill()
def bpalm(c,h,sw=0,seed=2):
    """push broom standing on its handle with green paper leaves taped on: foot at 0,0"""
    c.save(); c.rotate(sw*.25); c.move_to(0,0); c.line_to(0,-h); c.set_line_width(h*.034); col(c,'d9a45c'); c.stroke(); c.move_to(-h*.007,0); c.line_to(-h*.007,-h); c.set_line_width(h*.008); col(c,'f6d49a'); c.stroke(); c.translate(0,-h); r=np.random.default_rng(seed)
    rrect(c,-h*.15,-h*.05,h*.30,h*.055,h*.012); col(c,'a8703a'); c.fill(); [(c.move_to(-h*.135+k*h*.0208,-h*.05),c.line_to(-h*.15+k*h*.0232,-h*.125),c.set_line_width(h*.012),col(c,('e04f43','c23a38')[k%2]),c.stroke()) for k in range(14)]
    for i,a in enumerate((-2.75,-.35,-2.35,-.8,-1.95,-1.2)):
        l=h*(.50,.52,.50,.48,.40,.42)[i]; c.save(); c.translate((-.5+i%2)*h*.06,-h*.01); c.rotate(a+.10*math.sin(sw*3+i)+sw*.2); s_=1 if math.cos(a)>0 else -1; up=[(0,0)]; dn=[]; n=8
        for k in range(1,n+1): x=l*k/n; b=s_*l*.30*(k/n)**2; w=l*.17*math.sin(math.pi*min(.96,k/n*.85+.1)); up+=[(x-l*.05,b-w),(x-l*.02,b-w*.42)]; dn+=[(x-l*.05,b+w),(x-l*.02,b+w*.42)]
        q=up+[(l*1.06,s_*l*.36)]+dn[::-1]; c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.close_path(); col(c,('2f9a58','47b866','3aa85e')[i%3]); c.fill(); c.move_to(0,0); c.curve_to(l*.4,0,l*.7,s_*l*.14,l,s_*l*.31); c.set_line_width(h*.008); col(c,'1f7344'); c.stroke(); c.restore()
    c.save(); c.rotate(.3); c.rectangle(-h*.06,h*.00,h*.12,h*.03); col(c,'fff6dc',.85); c.fill(); c.restore(); c.restore()
def sofa(c,w,h1='8a5fd0',h2='5c3c9c',hi='b48cf0',back=True):
    """seen from behind (or front with cushions), centre bottom at 0,0, width w"""
    k=w/100; [(rrect(c,s*40*k-3*k,-5*k,6*k,6*k,1*k),col(c,'4a2c20'),c.fill()) for s in (-1,1)]
    rrect(c,-44*k,-40*k,88*k,36*k,9*k); lin(c,0,-40*k,0,-4*k,[(0,h1,1),(1,h2,1)]); c.fill()
    if not back: [(rrect(c,-36*k+j*36.5*k,-22*k,35.5*k,12*k,4*k),col(c,hi),c.fill()) for j in (0,1)]; [(rrect(c,-35*k+j*36*k,-37*k,34*k,17*k,4*k),col(c,mix(h1,hi,.45)),c.fill()) for j in (0,1)]
    else: c.move_to(-40*k,-35*k); c.curve_to(-20*k,-38.5*k,20*k,-38.5*k,40*k,-35*k); c.set_line_width(1.1*k); col(c,hi,.8); c.stroke(); [(c.move_to(q*k,-36*k),c.curve_to((q+1)*k,-25*k,(q-1)*k,-16*k,q*k,-5*k),c.set_line_width(.5*k),col(c,h2),c.stroke()) for q in (-15,15)]
    for s in (-1,1): rrect(c,s*45*k-7*k,-29*k,14*k,26*k,6*k); lin(c,0,-29*k,0,-3*k,[(0,hi,1),(.25,h1,1),(1,h2,1)]); c.fill()
def pcan(c,s,h='149bb8'):
    """open paint tin, foot at 0,0, size s"""
    c.move_to(-s*.42,-s*.86); c.curve_to(-s*.5,-s*1.5,s*.5,-s*1.5,s*.42,-s*.86); c.set_line_width(s*.035); col(c,'c9ced8'); c.stroke(); rrect(c,-s*.42,-s*.90,s*.84,s*.90,s*.07); lin(c,-s*.42,0,s*.42,0,[(0,'9aa4b8',1),(.3,'f2f5fa',1),(1,'8590a8',1)]); c.fill(); rrect(c,-s*.42,-s*.66,s*.84,s*.44,s*.02); col(c,h); c.fill()
    c.save(); c.translate(0,-s*.90); c.scale(1,.24); c.arc(0,0,s*.43,0,7); col(c,'dfe5ee'); c.fill(); c.arc(0,0,s*.36,0,7); col(c,mix(h,'ffffff',.15)); c.fill(); c.restore()
    for x,l,w in ((-.30,.50,.09),(-.12,.30,.07),(.22,.66,.10),(.34,.24,.06)): c.move_to(x*s,-s*.88); c.line_to(x*s,-s*.88+l*s); c.set_line_width(w*s); col(c,mix(h,'ffffff',.15)); c.stroke()
    c.move_to(-s*.30,-s*.44); c.curve_to(-s*.1,-s*.60,0,-s*.30,s*.14,-s*.44); c.curve_to(s*.2,-s*.50,s*.26,-s*.46,s*.32,-s*.42); c.set_line_width(s*.05); col(c,FOAM); c.stroke()
def paintfish(c,l,h,ph=0):
    """fish made of brush strokes, nose to the right, length l"""
    w=math.sin(ph)*.12; c.save(); c.rotate(w*.4)
    smooth(c,[(l*.5,0),(l*.2,-l*.21),(-l*.14,-l*.17),(-l*.30,-l*.02),(-l*.14,l*.15),(l*.2,l*.19)]); col(c,h); c.fill(); c.save(); c.translate(-l*.26,0); c.rotate(w*3); smooth(c,[(0,-l*.03),(-l*.26,-l*.20),(-l*.20,0),(-l*.26,l*.20),(0,l*.03)]); c.fill(); c.restore()
    for k,a in ((-.07,.75),(.05,.55)): c.move_to(-l*.18,k*l); c.curve_to(0,k*l-l*.06,l*.15,k*l-l*.05,l*.30,k*l); c.set_line_width(l*.045); col(c,'ffffff',a*.6); c.stroke()
    c.arc(l*.30,-l*.05,l*.042,0,7); col(c,'14233e'); c.fill(); c.arc(l*.312,-l*.062,l*.014,0,7); col(c,'ffffff'); c.fill(); c.restore()
def whale(c,l,h='2463a8',h2='123e78',ph=0):
    """paint whale leaping, nose up right, length l, centre 0,0"""
    c.save(); smooth(c,[(l*.48,-l*.10),(l*.36,-l*.24),(l*.06,-l*.24),(-l*.22,-l*.08),(-l*.44,l*.10),(-l*.30,l*.14),(l*.0,l*.12),(l*.34,l*.06)]); lin(c,0,-l*.24,0,l*.14,[(0,h,1),(1,h2,1)]); c.fill()
    c.move_to(l*.46,-l*.07); c.curve_to(l*.3,l*.05,l*.02,l*.10,-l*.20,l*.10); c.curve_to(-l*.02,l*.14,l*.3,l*.09,l*.46,-l*.07); c.close_path(); col(c,'e8f6f4'); c.fill(); [(c.move_to(l*(.40-.05*k),-l*.01+l*.012*k),c.curve_to(l*(.28-.05*k),l*(.05+.01*k),l*.1,l*.08,l*(-.06-.03*k),l*.105),c.set_line_width(l*.005),col(c,h2,.5),c.stroke()) for k in range(3)]
    c.save(); c.translate(-l*.40,l*.09); c.rotate(.5+.2*math.sin(ph)); smooth(c,[(0,-l*.03),(-l*.16,-l*.15),(-l*.13,-l*.01),(-l*.17,l*.12),(0,l*.04)]); col(c,h); c.fill(); c.restore(); c.save(); c.translate(l*.12,l*.05); c.rotate(.9+.25*math.sin(ph)); smooth(c,[(0,-l*.05),(l*.20,-l*.03),(l*.23,l*.02),(0,l*.05)]); col(c,h2); c.fill(); c.restore()
    c.arc(l*.33,-l*.085,l*.014,0,7); col(c,'0c1a38'); c.fill(); [(c.move_to(l*(.26-.1*k),-l*.19),c.curve_to(l*(.16-.1*k),-l*.215,l*(.08-.1*k),-l*.18,l*(0-.1*k),-l*.14),c.set_line_width(l*.012),col(c,'7fc8ea',.6),c.stroke()) for k in range(2)]; c.restore()
def plane(c,l):
    """paper plane folded from a plane ticket, nose right"""
    poly(c,[(l*.5,0),(-l*.5,-l*.26),(-l*.30,0)],'ffffff'); poly(c,[(l*.5,0),(-l*.30,0),(-l*.42,l*.20)],'cfe0ee'); poly(c,[(l*.5,0),(-l*.5,l*.14),(-l*.30,0)],'eef6fb'); [(c.move_to(-l*.36+k*l*.05,-l*.16+k*l*.022),c.line_to(-l*.24+k*l*.05,-l*.05+k*l*.008),c.set_line_width(l*.012),col(c,'f4503f',.8),c.stroke()) for k in range(4)]
def gull(c,s,f): c.move_to(-s,-s*.25-s*.5*f); c.curve_to(-s*.6,-s*.6*f-s*.2,-s*.2,-s*.2,0,0); c.curve_to(s*.2,-s*.2,s*.6,-s*.6*f-s*.2,s,-s*.25-s*.5*f); c.set_line_width(s*.16); col(c,'ffffff'); c.stroke()
# ---------- winter indoors / outdoors ----------
def wframe(c,x,y,w,h,pane=True,fr_='efe4d8',cur=None):
    if pane:
        rrect(c,x,y,w,h,6); lin(c,0,y,0,y+h,[(0,'0c1440',1),(1,'40528e',1)]); c.fill(); c.save(); c.rectangle(x,y,w,h); c.clip(); r=np.random.default_rng(int(x)%99); q=x-w*.1
        while q<x+w: ww=w*r.uniform(.14,.3); hh=h*r.uniform(.14,.40); c.rectangle(q,y+h-hh,ww,hh); col(c,'1a2450'); c.fill(); c.rectangle(q,y+h-hh,ww,h*.022); col(c,'dfe8ff'); c.fill(); [(c.rectangle(q+ww*.25,y+h-hh*.7,ww*.18,hh*.16),col(c,'ffcf7a',.9),c.fill()) if r.random()<.6 else None]; q+=ww
        c.restore()
    f=w*.045; c.set_line_width(f); col(c,fr_); c.rectangle(x,y,w,h); c.stroke(); c.rectangle(x+w/2-f*.35,y,f*.7,h); c.rectangle(x,y+h*.46,w,f*.7); c.fill(); rrect(c,x-w*.07,y+h,w*1.14,h*.045,4); c.fill(); rrect(c,x+f*.4,y+h-h*.035,w-f*.8,h*.05,h*.02); col(c,'f4f8ff'); c.fill()
    if cur:
        for s in (-1,1):
            X=x+w/2+s*w*.60; c.move_to(X-s*w*.20,y-h*.08); c.curve_to(X-s*w*.10,y+h*.5,X-s*w*.02,y+h*.8,X-s*w*.06,y+h*1.25); c.line_to(X+s*w*.14,y+h*1.25); c.line_to(X+s*w*.12,y-h*.08); c.close_path(); col(c,cur); c.fill()
        c.move_to(x-w*.28,y-h*.085); c.line_to(x+w*1.28,y-h*.085); c.set_line_width(f*.7); col(c,'caa06a'); c.stroke()
def wsnow(fr,cm,d,x,y,w,h,t,n=26):
    a,b=cm.pt(x,y,d); z=1+(cm.z-1)*d; w*=z; h*=z; r=np.random.default_rng(3)
    for _ in range(n): u,v,p=r.random(3); X=a+((u*w+t*16*p)%w); Y=b+((v*h+t*h*(.16+.2*p))%h); cv2.circle(fr,(int(X*16),int(Y*16)),int((1.6+2.6*p)*16),bgr('e8f0ff'),-1,cv2.LINE_AA,4)
def radiator(c,x,y,w,h):
    for k in range(8): rrect(c,x+w*k/8,y-h,w/8*.84,h,w*.03); lin(c,x+w*k/8,0,x+w*(k+1)/8,0,[(0,'e6dfe0',1),(1,'a59db0',1)]); c.fill()
    c.rectangle(x-w*.03,y-h*.84,w*1.06,h*.05); c.rectangle(x-w*.03,y-h*.16,w*1.06,h*.05); col(c,'b9b0bd'); c.fill()
def bricks(c,x0,y0,x1,y1,wall,dark,seed=1,bh=18):
    r=np.random.default_rng(seed); c.rectangle(x0,y0,x1-x0,y1-y0); col(c,wall); c.fill()
    for _ in range(int((x1-x0)*(y1-y0)/5200)): X,Y=r.uniform(x0,x1-50),y0+bh*int(r.uniform(0,(y1-y0)/bh)); c.rectangle(X,Y,44,bh-4); col(c,dark if r.random()<.6 else mix(wall,'ffffff',.10),.55); c.fill()
def bwin(c,x,y,w,h,lit=None,sn='eef4ff',stone='c8bccb'):
    c.rectangle(x-w*.10,y-h*.09,w*1.2,h*.09); c.rectangle(x-w*.12,y+h,w*1.24,h*.08); col(c,stone); c.fill(); rrect(c,x-w*.12,y+h-h*.055,w*1.24,h*.085,h*.035); col(c,sn); c.fill(); c.rectangle(x,y,w,h); lin(c,0,y,0,y+h,[(0,lit or '1c2450',1),(1,mix(lit,'ff9a50',.35) if lit else '2c3768',1)]); c.fill()
def bbars(c,x,y,w,h,k='efe6ea'): c.set_line_width(w*.05); col(c,k); c.rectangle(x,y,w,h); c.stroke(); c.rectangle(x+w*.48,y,w*.04,h); c.rectangle(x,y+h*.47,w,h*.035); c.fill()
def desklamp(c,s,h1='f4503f',h2='c23434'):
    """desk lamp, foot at 0,0, height about s, head pointing left-down; bulb centre at (-.34s,-.80s)"""
    rrect(c,-s*.16,-s*.045,s*.32,s*.05,s*.02); col(c,h2); c.fill(); c.move_to(0,-s*.04); c.line_to(s*.20,-s*.50); c.line_to(-s*.12,-s*.95); c.set_line_width(s*.028); col(c,'d8d2dc'); c.stroke(); [(c.arc(a*s,b*s,s*.032,0,7),col(c,'8a8496'),c.fill()) for a,b in ((.20,-.50),(-.12,-.95))]
    c.save(); c.translate(-s*.24,-s*.90); c.rotate(.62); c.move_to(-s*.06,-s*.13); c.curve_to(s*.02,-s*.15,s*.10,-s*.10,s*.11,-s*.03); c.line_to(s*.14,s*.20) if 0 else None; c.curve_to(s*.2,s*.05,s*.2,s*.1,s*.17,s*.17); c.line_to(-s*.20,s*.17); c.curve_to(-s*.20,s*.02,-s*.14,-s*.09,-s*.06,-s*.13); c.close_path(); lin(c,-s*.2,0,s*.2,0,[(0,mix(h1,'ffffff',.25),1),(1,h2,1)]); c.fill(); c.restore()
def snowcar(c,w,h1='5a78c8',h2='34488c',wheels=True):
    """parked car side, foot 0,0, width w, thick snow on top"""
    k=w/100
    if wheels: [(c.arc(x*k,-7*k,7.5*k,0,7),col(c,'12142a'),c.fill(),c.arc(x*k,-7*k,3.6*k,0,7),col(c,'a9b2cc'),c.fill()) for x in (-29,29)]
    c.move_to(-48*k,-8*k); c.curve_to(-50*k,-20*k,-46*k,-23*k,-34*k,-24*k); c.curve_to(-26*k,-37*k,-20*k,-39*k,-4*k,-39*k); c.curve_to(12*k,-39*k,18*k,-34*k,26*k,-25*k); c.curve_to(42*k,-23*k,49*k,-20*k,48*k,-8*k); c.close_path(); lin(c,0,-39*k,0,-8*k,[(0,h1,1),(1,h2,1)]); c.fill()
    for p in ([(-29,-25),(-23,-34.5),(-7,-35.5),(-7,-25)],[(-4,-25),(-4,-35.5),(8,-34.5),(18,-25)]): poly(c,[(a*k,b*k) for a,b in p],'bcd6f4')
    c.move_to(-28*k,-36*k); c.curve_to(-22*k,-48*k,14*k,-49*k,18*k,-34*k); c.curve_to(8*k,-37*k,-16*k,-39*k,-28*k,-34*k); c.close_path(); col(c,'f2f7ff'); c.fill(); c.move_to(22*k,-25*k); c.curve_to(28*k,-32*k,44*k,-28*k,47*k,-20*k); c.curve_to(40*k,-22*k,30*k,-24*k,22*k,-25*k); c.close_path(); c.fill()
def paintspots(c,pts,h='149bb8'): [(c.arc(x,y,r,0,7),col(c,h),c.fill()) for x,y,r in pts]
