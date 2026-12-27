from winter import *
from lines import load
SNIP=VERT and os.environ.get('SNIP','1')=='1'
S0,S1=(121.3,151.9) if SNIP else (0,169.2)
L=load(); M=Music(); cx=W/2
V=lambda a,b:b if VERT else a
BT=[b['time_s'] for b in json.load(open('beats.json'))['beats']]
def beat(t): return float(np.interp(t,BT,range(len(BT)))) if t<BT[-1] else len(BT)-1+(t-BT[-1])/.5
_L={}
def Y(k,fn):
    if k not in _L: _L[k]=fn()
    return _L[k]
def base(): return np.zeros((H,W,3),np.uint8)
def addpoly(fr,pts,h,a,blur=5):
    o=np.zeros((H//4,W//4,3),np.uint8); cv2.fillPoly(o,[np.int32([(p[0]*4,p[1]*4) for p in pts])],bgr(h),cv2.LINE_AA,4); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),blur),(W,H),interpolation=cv2.INTER_LINEAR),alpha=a),fr)
def over(*ls):
    o=ls[0].astype(np.float32)
    for l in ls[1:]: l=l.astype(np.float32); o=o*(1-l[...,3:]/255)+l
    return np.clip(o,0,255).astype(np.uint8)
NT=[(0,'0a1240'),(.35,'1c2f7c'),(.6,'4453a8'),(.76,'8d79bd'),(.9,'e39aa8'),(1,'ffc09a')]      # winter night, town glow
MM=[(0,'5a2f6a'),(.3,'a8527c'),(.55,'ec8a78'),(.75,'ffc07c'),(1,'ffe6a8')]                     # last year = golden dusk
DK=[(0,'040a26'),(.5,'0c1f52'),(.8,'214079'),(1,'3a5f98')]                                      # the bridge
DW=[(0,'7fa6e8'),(.35,'b9b8ec'),(.6,'ffc4bf'),(.8,'ffdfae'),(1,'fff3cf')]                       # New Year's morning
WL=('3a4590','46509c','584f98','6a5596','335088'); RF='232c66'; SN='dfe9ff'; WN=('ffd98f','ffc66a','ffe6b0')
ML=('9a4f72','b05f70','86456e','c0706a'); MR='5f2f58'; MS='ffe2c4'
CT=('33489a','5a74c4','93a8e4','dfe8ff'); CM=('9a5a86','d07a86','ffb08a','ffeac0'); CD=('a89ad0','e0b0c4','ffd8c4','fffaf0')
CL=('ff5f7f','ffd56a','6fd0ff','8ff0b8','ffb06a','d890ff'); G='ffd070'
MITTS=('e0445c','a82c48','fff0dc','f2ae35','c67f28'); MITTH=('39426e','232a4c','5a6488','41609f','2d4478')
def bokeh(fr,t,seed=3,n=46,y0=.12,y1=.8,hs=('ffb35a','ffd68a','8fb0ff','ff8f9f','ffe6b0'),a=.55,s=1):
    r=np.random.default_rng(seed); o=np.zeros((H//4,W//4,3),np.uint8)
    for k in range(n):
        x,y,p=r.random(3); rr=int(S*(.012+.030*r.random())*s/4)+2; b=.5+.5*math.sin(t*.7+p*9); cv2.circle(o,(int((x*W+6*math.sin(t*.3+p*6))/4),int(H*(y0+(y1-y0)*y)/4)),rr,tuple(int(v*(.35+.4*b)) for v in bgr(hs[k%len(hs)])),-1,cv2.LINE_AA)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),1.2),(W,H),interpolation=cv2.INTER_LINEAR),alpha=a),fr)
def halo(fr,x,y,r,a=1,h=G): glow(fr,x,y,int(r*4.6),h,.42*a); glow(fr,x,y,int(r*2.4),'ffe9b0',.35*a)
def star(fr,x,y,r,rot=0,sx=1,a=1,g=1): halo(fr,x,y,r,g*a); dyn(fr,x,y,r*2.6,r*2.6,lambda c:gstar(c,0,0,r,rot,sx),a=a)
def twinkle(fr,x,y,r,a):
    if a<=.02: return
    for q in (0,1.5708): dx,dy=math.cos(q)*r,math.sin(q)*r; cv2.line(fr,(int(x-dx),int(y-dy)),(int(x+dx),int(y+dy)),tuple(int(z*min(1,a)) if False else z for z in (225,250,255)),max(1,int(r*.05)),cv2.LINE_AA)
    glow(fr,x,y,int(r*.9),'fff6d8',.7*a)
def ice(c,ex,ey,rx,ry,hi='dff0ff',lo='6f9ae0',rim='f6faff',seed=2,scr='ffffff'):
    """oval rink in perspective with a snow rim"""
    c.save(); c.translate(ex,ey+ry*.05); c.scale(rx*1.05,ry*1.09); c.arc(0,0,1,0,7); c.restore(); col(c,rim); c.fill()
    def el(): c.save(); c.translate(ex,ey); c.scale(rx,ry); c.arc(0,0,1,0,7); c.restore()
    el(); lin(c,0,ey-ry,0,ey+ry,[(0,hi,1),(1,lo,1)]); c.fill(); el(); c.save(); c.clip(); r=np.random.default_rng(seed)
    for _ in range(46): a=r.uniform(0,6.28); k=r.uniform(.25,.95); c.save(); c.translate(ex+r.normal(0,rx*.06),ey); c.scale(rx*k,ry*k); c.arc(0,0,1,a,a+r.uniform(.3,1.3)); c.restore(); c.set_line_width(r.uniform(1,3)); col(c,scr,r.uniform(.12,.42)); c.stroke()
    c.restore(); c.new_path()
def streaks(fr,cm,d,L_,y,ln,a=.3):   # lights mirrored in the ice
    for x,h in L_: X,Yy=cm.pt(x,y,d); addpoly(fr,[(X-S*.012,Yy),(X+S*.012,Yy),(X+S*.020,Yy+ln),(X-S*.020,Yy+ln)],h,a,5)
def numb(fr,s,x,y,sz,t,a,b,h='ffe6a8'):
    k=ez((t-a)/.18)*ez((b-t)/.35)
    if k>0: glow(fr,x,y,int(sz*.95),'ffb84a',.38*k); text(fr,s,font('title',int(sz)),x,y-sz*.66,h,k*.96,scale=1+.14*(1-ez((t-a)/.3)),shadow=.35,gl=.3)
def FW(seed,t0,t1,every,x0,x1,y0,y1,R0,R1):
    r=np.random.default_rng(seed); o=[]; t=t0; k=0
    while t<t1: o.append((W*r.uniform(x0,x1),H*r.uniform(y0,y1),S*r.uniform(R0,R1),t,CL[k%len(CL)],int(seed*100+k))); t+=every*r.uniform(.7,1.2); k+=1
    return o
def nightsky(fr,cm,p,st=NT,n=420,sd=8,cl=CT,cy=.60,ox=0,mode=None):
    cm.put(fr,Y(p+'sky',lambda:sky(st)),.04)
    if n: cm.put(fr,Y(p+'st',lambda:stars(n,sd,.6,milky=False)),.05)
    if cl: cm.put(fr,Y(p+'cl',lambda:over(cloud(W*.12,H*cy,W*.75,H*V(.16,.09),sd+1,tones=cl),cloud(W*.95,H*(cy-.01),W*.7,H*V(.20,.10),sd+3,tones=cl))),.12,ox=ox)
# ---- 1 the falling star over the rink
def s_hook(t):
    fr=base(); e=M.level(t); q=t/5; cm=Cam(1.02+.09*ez(q),dx=V(-30,0)*(1-q),fx=W*V(.72,.5),fy=H*.60); nightsky(fr,cm,'a',ox=q*30,cy=V(.60,.52)); gy=H*V(.66,.60)
    cm.put(fr,Y('a2',lambda:lay(lambda c:(gables(c,gy,3,S*.13,S*.19,S*.10,S*.17,('5a62ae','6a66b0','7a6cb0'),'3a4590','b9c8f4',WN,lit=.6),))),.3)
    tx,th=W*V(.595,.30),S*V(.58,.52); cm.put(fr,Y('a3',lambda:lay(lambda c:tower(c,tx,gy+S*.02,th,'5a66b8','3c478f','262f70',SN))),.45); hands_(fr,cm,.45,tx,gy+S*.02-th*.665,th*.082,300)
    ex,ey,rx,ry=W*V(.62,.5),H*V(.835,.775),W*V(.50,.66),H*V(.155,.115); PS=[W*V(.18,-.02),W*V(.44,.36),W*V(.72,.70),W*V(.985,1.02)]; ph_=gy-S*.17
    sw=[swag(PS[k],ph_,PS[k+1],ph_,S*.05,V(9,8)) for k in range(3)]
    def g1(c):
        gables(c,gy+S*.055,12,S*.17,S*.24,S*.10,S*.19,WL,RF,SN,WN,x0=-PX,x1=W*V(.36,.02),lit=.75); gables(c,gy+S*.055,19,S*.17,S*.24,S*.10,S*.19,WL,RF,SN,WN,x0=W*V(.80,.72),lit=.75)
        for x,h in ((V(.40,.12),.26),(V(.455,.20),.19),(V(.755,.62),.22),(V(.80,.70),.28)): pine(c,W*x,gy+S*.075,S*h)
        snowbank(c,gy+S*.06,S*.012,4,'dfe8ff','8ea6e4'); ice(c,ex,ey,rx,ry)
        for X in PS: c.rectangle(X-4,ph_,8,S*.25); col(c,'2a3270'); c.fill()
        [wire(c,p,'2a3270',3) for p in sw]
    cm.put(fr,Y('a4',lambda:lay(g1)),.7); [bulbs(fr,cm,.7,p,t,e=e) for p in sw]; streaks(fr,cm,.7,[(W*V(x,z),h) for x,z,h in ((.42,.25,'ffd58a'),(.56,.45,'ffc66a'),(.72,.62,'ffe0a0'),(.88,.82,'ffb87a'))],ey-ry*.8,ry*1.1,.22)
    for k,(o,who) in enumerate(((0,'he'),(.36,'she'),(.62,'he'))):   # far skaters
        a=t*.42+o*6.28; x=ex+rx*.62*math.cos(a); y=ey-ry*.45+ry*.30*math.sin(a); f=1 if math.sin(a)<0 else -1; act(fr,cm,.7,x,y,S*V(.115,.10),lambda c:wc(c,who,f=f,**glide(t*1.1+o*3),pal=dict(top=('7a5a9a','4f8f9a','b0607a')[k],top2=('5a4480','36707e','8a4464')[k],hat=('d8c0f0','ffd0a0','9fc0ff')[k],scarf='e8d8f8',scarf2='b8a8d0')),rim='ffe0b0')
    px,hh=W*V(.765,.52),S*V(.60,.60); py=H*V(1.035,.93); cm.put(fr,Y('a6',lambda:lay(lambda c:snowbank(c,H*V(.985,.905),S*.014,9,'eef3ff','8fa4e0'))),1)
    s=math.sin(t*1.3); up=ez(t/2.2); hd=(13+3*up,-78-26*up); act(fr,cm,1,px,py,hh,lambda c:bk(c,'she',hands=((-12,-49+s),hd),tilt=7*up,lean=1.5,skate=False,wv=1.5*s,tail=(-6,17),flap=.8*s),rim='ffd890',side=1,k=1)
    k=t/5; sx=px+hh*(.20+.05*math.sin(t*1.7)); y=H*V(.09,.36)+(py-hh*1.30-H*V(.09,.36))*ez(k*.95); X,Yy=cm.pt(sx+S*.04*math.sin(t*2.1),y); r=S*V(.075,.085)
    for j in range(16): glow(fr,X-S*.04*math.sin(t*2.1)+S*.04*math.sin((t-j*.07)*2.1),Yy-j*S*.022,int(S*.035*(1-j/18)),G,.30*(1-j/16))
    star(fr,X,Yy,r*(1+.05*M.kick(t)),.25*math.sin(t*1.4),math.cos(t*1.9)*.55+.5); twinkle(fr,X+r*.4,Yy-r*.5,r*.9,max(0,math.sin(t*3))**6)
    confetti(fr,t+3,V(26,22),5,70,20,8); snow(fr,t,150); flakes(fr,t,6,a=.16); return fr,e
# ---- 2 shaking the coat out
def room(c,wx,wy,ww,wh,fl,wall='5a3f6e',wall2='38285a'):
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-PX,-PY,LW,LH); c.rectangle(wx,wy,ww,wh); lin(c,0,0,W,0,[(0,wall,1),(1,wall2,1)]); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
    for k in range(-2,40): c.rectangle(k*S*.075,-PY,3,LH) if not (wx-10<k*S*.075<wx+ww+10) else None
    col(c,'ffd0b0',.05); c.fill(); b=S*.018
    for a in ((wx-b,wy-b,ww+2*b,b),(wx-b,wy,b,wh),(wx+ww,wy,b,wh),(wx+ww/2-b*.35,wy,b*.7,wh),(wx,wy+wh*.46,ww,b*.6)): c.rectangle(*a); col(c,'f0d8c8'); c.fill()
    c.rectangle(wx-b*2,wy+wh,ww+4*b,b*1.4); col(c,'ffe8d4'); c.fill(); rrect(c,wx+4,wy+wh-b*.9,ww*.46,b*.9,b*.4); rrect(c,wx+ww*.53,wy+wh-b*.8,ww*.45,b*.8,b*.4); col(c,'f4f8ff'); c.fill()
    c.rectangle(-PX,fl,LW,LH); lin(c,0,fl,0,H+PY,[(0,'8a5a52',1),(1,'3a2440',1)]); c.fill(); c.rectangle(-PX,fl-S*.035,LW,S*.035); col(c,'e8cdbb'); c.fill()
    for k in range(-9,10): c.move_to(cx+k*S*.13,fl); c.line_to(cx+k*S*.30,H+PY); c.set_line_width(2.5); col(c,'4a2c40',.6); c.stroke()
def coatshape(c,s,P=PW['she'],k=1):
    """empty coat held by the shoulders, 0,0 = collar; s = shake -1..1"""
    top,t2=P['top'],P['top2']; w=lambda y:s*(y/46)**2*13
    for m in (-1,1): c.move_to(m*9,2); c.curve_to(m*14,9,m*15+w(20)*.8,18,m*(13-3*s*m)+w(28),30); c.set_line_width(6.4); col(c,t2 if m<0 else mix(top,t2,.35)); c.stroke(); c.arc(m*(13-3*s*m)+w(29),31,3.4,0,7); col(c,P['scarf']); c.fill()
    c.move_to(-10,0); c.curve_to(-4,-3,4,-3,10,0); c.curve_to(11+w(14),14,11+w(28),30,14+w(46),46+s*2); c.curve_to(6+w(47),49,-6+w(47),47,-14+w(46),46-s*2); c.curve_to(-11+w(28),30,-11+w(14),14,-10,0); c.close_path(); lin(c,-14,0,14,0,[(0,t2,1),(.5,top,1),(1,top,1)]); c.fill()
    c.move_to(0,0); c.curve_to(w(16),16,w(30),30,w(46),47); c.set_line_width(.8); col(c,t2); c.stroke(); [(c.arc(2.2+w(y),y,1,0,7),col(c,P['scarf']),c.fill()) for y in (9,19,29)]; rrect(c,-10+w(28),27,7,1.6,.6); rrect(c,4+w(28),27,7,1.6,.6); col(c,t2); c.fill(); smooth(c,[(-6,-1),(-3,-5),(3,-5),(6,-1),(0,3)]); col(c,t2); c.fill()
def s_coat(t):
    fr=base(); e=M.level(t); q=(t-5)/7.3; cm=Cam(1.03+.10*ez(q),dx=-20+45*q,fx=W*V(.55,.5),fy=H*.55); nightsky(fr,cm,'b',n=160,cl=None); wx,wy,ww,wh=W*V(.10,.08),H*V(.12,.13),S*V(.62,.62),S*V(.56,.60); fl=H*V(.80,.76)
    cm.put(fr,Y('b1',lambda:lay(lambda c:(gables(c,wy+wh+S*.02,23,S*.15,S*.21,S*.16,S*.26,WL,RF,SN,WN,x0=wx-S*.2,x1=wx+ww+S*.2),))),.35); snow(fr,t,90,y1=.75)
    hx0=W*V(.905,.86)
    def rm(c):
        room(c,wx,wy,ww,wh,fl); X=W*V(.80,.90); 
        c.rectangle(W*V(.60,.02) if not VERT else W*.76,H*V(.30,.30),W*V(.29,.40),S*.018); col(c,'e8cdbb'); c.fill()   # hook rail
        for k in range(V(4,2)): x=W*V(.635,.82)+k*W*V(.075,.14); c.arc(x,H*.30+S*.032,S*.010,0,7); col(c,'ffd56a'); c.fill()
        x=W*V(.717,.82); c.move_to(x,H*.30+S*.03); c.curve_to(x-S*.02,H*.30+S*.12,x-S*.03,H*.30+S*.2,x-S*.012,H*.30+S*.27); c.set_line_width(S*.035); col(c,'c05a7a'); c.stroke()
        c.save(); c.translate(W*V(.50,.42),fl+S*.12); c.scale(1,.22); c.arc(0,0,S*.36,0,7); col(c,'b04a62'); c.fill(); c.arc(0,0,S*.31,0,7); col(c,'d8707a'); c.fill(); c.arc(0,0,S*.26,0,7); col(c,'b04a62'); c.fill(); c.restore()
        x,y=W*V(.945,.90),fl; c.rectangle(x-3,y-S*.42,6,S*.42); col(c,'3a2440'); c.fill(); poly(c,[(x-S*.05,y-S*.42),(x+S*.05,y-S*.42),(x+S*.034,y-S*.53),(x-S*.034,y-S*.53)],'ffe2a8')
    cm.put(fr,Y('b2',lambda:lay(rm)),1); x,y=cm.pt(W*V(.945,.90),fl-S*.47); glow(fr,x,y,S*.42,'ffb35a',.6); x,y=cm.pt(wx+ww/2,wy+wh*.5); glow(fr,x,y,S*.6,'8fb0ff',.14)
    b=beat(t); sh=math.sin(math.pi*b)*(.35+.65*ez((t-6.0)/.5)*ez((10.6-t)/.8)); hh=S*V(.60,.60); px,py=W*V(.44,.36),fl+S*.115; lift=abs(sh)
    sweater=dict(top='f6e6d4',top2='d8bfae',mitt='d39a78',scarf='f6e6d4',boot='d8707a',boot2='a84a5e')
    hb=(20+1.5*sh,-76-5*lift); act(fr,cm,1,px,py,hh,lambda c:(shade(c,20,.45,'1a0c24'),wc(c,'she',front=(hb[0]-3,hb[1]+4),back=(hb[0]+1,hb[1]),hat=False,scarf=False,skate=False,hem=-2,pal=sweater,lean=2-3*sh,tilt=5,hair=(-3-2*sh,21))),rim='ffcf90',side=1)
    X,Yy=cm.pt(px+hh*(hb[0]+8)/100,py+hh*(hb[1]-1)/100); u=hh/100*cm.z; dyn(fr,X,Yy+u*22,u*80,u*90,lambda c:(c.scale(u,u),c.translate(0,-22),coatshape(c,sh)))
    k=(t-8.3)/3.6   # the star slips out of the pocket
    if k>0:
        k=min(1,k); x=X+u*6+S*.10*k+S*.035*math.sin(k*13); y=Yy+u*28+(cm.pt(0,fl+S*.12)[1]-Yy-u*28)*(k**1.5)*.93
        for j in range(10): glow(fr,x-S*.035*(math.sin(k*13)-math.sin(k*13-j*.2)),y-j*S*.013*min(1,k*4),int(S*.022*(1-j/12)),G,.3)
        star(fr,x,y,S*.030,t*1.2,math.cos(t*4)*.7+.3,g=1.1)
    for j in range(8):
        g=(t-6.6-.5*(j%4))/1.6
        if 0<g<1: glow(fr,X+u*(-10+3*j)+S*.05*math.sin(j*3)*g,Yy+u*30+S*.2*g*g,int(S*.010),'ffe6b0',.5*(1-g))
    motes(fr,t,16,'ffd9a0',size=3,a=.6,y0=.2,y1=.8); return fr,e
# ---- 3 it lands
def s_fall(t):
    fr=base(); e=M.level(t); q=(t-12.3)/6.4; cm=Cam(1.18-.16*ez(q),dy=-S*.10*(1-ez(q)),fx=cx,fy=H*.72); ld=17.3; hy=H*V(.18,.24)
    def fl(c):
        c.rectangle(-PX,-PY,LW,LH); lin(c,0,hy,0,H,[(0,'6a4058',1),(.55,'a8685a',1),(1,'5a3448',1)]); c.fill(); c.rectangle(-PX,-PY,LW,hy+PY); lin(c,0,-PY,0,hy,[(0,'3a2856',1),(1,'5c4070',1)]); c.fill(); c.rectangle(-PX,hy-S*.07,LW,S*.07); col(c,'e8cdbb'); c.fill(); c.rectangle(-PX,hy-S*.004,LW,S*.012); col(c,'2a1830',.7); c.fill()
        r=np.random.default_rng(6); vx,vy=cx,hy-S*.55
        for k in range(-14,15):
            x0=cx+k*S*.155; f=lambda y:vx+(x0-vx)*(y-vy)/(hy-vy); c.move_to(f(hy),hy); c.line_to(f(H+PY),H+PY); c.set_line_width(4); col(c,'3a2034',.8); c.stroke()
            for _ in range(5): a=r.uniform(.1,.9); d=x0+S*.155*a; g=lambda y:vx+(d-vx)*(y-vy)/(hy-vy); y=hy+r.random()*(H-hy); c.move_to(g(y),y); c.line_to(g(y+S*.2),y+S*.2); c.set_line_width(2); col(c,'5a3040',.45); c.stroke()
            y=hy+(H-hy)*r.uniform(.12,.9); g=lambda u:vx+(u-vx)*(y-vy)/(hy-vy); c.move_to(g(x0),y); c.line_to(g(x0+S*.155),y); c.set_line_width(4); col(c,'3a2034',.8); c.stroke()
    cm.put(fr,Y('c0',lambda:lay(fl)),1)
    addpoly(fr,[cm.pt(W*V(.05,-.1),hy+S*.05),cm.pt(W*V(.30,.35),hy+S*.05),cm.pt(W*V(.62,.95),H*.98),cm.pt(W*V(.18,.15),H*.98)],'8fb0ff',.18,12)   # moonlight
    def feet(c):   # her socks at the top of the frame
        for s,x in ((-1,W*V(.665,.66)),(1,W*V(.755,.86))):
            y=hy+S*V(.17,.16); c.save(); c.translate(x,y+S*.028); c.scale(1,.2); rad(c,0,0,S*.12,'1a0c24',.6); c.restore(); c.rectangle(x-S*.042,-PY,S*.084,y-S*.08+PY); lin(c,x-S*.05,0,x+S*.05,0,[(0,'362d58',1),(1,'5a4c84',1)]); c.fill(); smooth(c,[(x-S*.045,y-S*.13),(x+S*.045,y-S*.13),(x+S*.05,y-S*.02),(x+S*.052,y+S*.028),(x-S*.052,y+S*.028),(x-S*.05,y-S*.02)]); col(c,'d8707a'); c.fill(); [ (c.rectangle(x-S*.045,y-S*(.115-.028*j),S*.09,S*.012),col(c,'ffe6d0'),c.fill()) for j in range(3)]
    cm.put(fr,Y('c1',lambda:lay(feet)),1)
    k=min(1,max(0,(t-12.2)/(ld-12.2))); fx_,fy_=W*V(.42,.48),H*V(.62,.66); rr=S*V(.135,.15); sg=math.sin(k*11)*(1-k)
    x,y=cm.pt(fx_+S*.22*sg,H*V(-.05,.18)+(fy_-H*V(-.05,.18))*(1-(1-k)**1.25)); dn=ez((t-ld+.35)/.35); hgt=(1-k)
    sx,sy=cm.pt(fx_+S*.22*sg,fy_+S*.03); c_=.55*(1-hgt*.8); dyn(fr,sx,sy,rr*4,rr*2,lambda c:(c.scale(1,.36),rad(c,0,0,rr*(1.1+hgt*.8),'14081c',c_)))
    pul=math.exp(-1.6*max(0,t-ld)) if t>ld else 0; x0,y0=cm.pt(fx_,fy_)
    if pul>.03: g=t-ld; [cv2.ellipse(fr,(int(x0),int(y0)),(int(S*(.16+.30*g+.08*j)),int(S*(.16+.30*g+.08*j)*.42)),0,0,360,tuple(int(z*pul) for z in bgr('ffd890')),2,cv2.LINE_AA) if pul>.25 else None for j in range(2)]
    glow(fr,x,y,int(S*.62),'ffb84a',.30+.25*pul+.12*e); sq=.62 if dn>.5 else 1; rot=.5*sg+.18; flip=(math.cos(t*2.6)*.75) if dn<=0 else math.cos(t*2.6)*.75*(1-dn)+dn
    p=patch(rr*2.7,rr*2.7,lambda c:(c.translate(rr*1.35,rr*1.35),gstar(c,0,0,rr,rot,flip))); h2=int(rr*2.7*(1-.40*dn)); p=cv2.resize(p,(p.shape[1],h2),interpolation=cv2.INTER_AREA); paste(fr,p,x-rr*1.35,y-h2/2)
    twinkle(fr,x+rr*.3,y-rr*.32,rr*.8,max(0,math.sin(t*2.4+1))**8); motes(fr,t,30,'ffd68a',size=4,a=.8,y0=.05,y1=.95); return fr,e
# ---- 4 last year
def s_open(t):
    fr=base(); e=M.level(t); q=(t-18.7)/8.5; cm=Cam(1.16-.13*ez(q),dx=V(60,20)*(1-ez(q)),fx=W*.45,fy=H*.6); cm.put(fr,Y('d0',lambda:sky(MM)),.04); gy=H*V(.60,.56); x,y=cm.pt(W*V(.30,.5),gy-S*.10,.1); glow(fr,x,y,int(S*.8),'ffe6a0',.6); cv2.circle(fr,(int(x),int(y)),int(S*.085),bgr('fff6d4'),-1,cv2.LINE_AA)
    cm.put(fr,Y('d1',lambda:over(cloud(W*.16,H*V(.42,.44),W*.6,H*V(.18,.09),31,tones=CM),cloud(W*.86,H*V(.36,.40),W*.6,H*V(.22,.10),34,tones=CM))),.12,ox=q*30)
    ex,ey,rx,ry=W*.5,H*V(.80,.745),W*V(.56,.78),H*V(.165,.125); PS=[W*(-.02),W*V(.27,.33),W*V(.55,.68),W*V(.83,1.03),W*1.11]; tp=gy-S*.10; sw=[swag(PS[k],tp,PS[k+1],tp,S*.05,V(9,7)) for k in range(V(4,3))]
    def g(c):
        gables(c,gy,41,S*.14,S*.21,S*.09,S*.17,ML,MR,MS,('fff0b8','ffe08a'),lit=.7); tower(c,W*V(.80,.76),gy+S*.02,S*V(.46,.44),'b8688a','8a4a78','5f2f58',MS)
        for X,h in ((V(.06,.04),.30),(V(.13,.16),.22),(V(.665,.90),.24),(V(.93,1.0),.33)): pine(c,W*X,gy+S*.045,S*h,'6a3a62','8a4c6c','ffe2c8')
        snowbank(c,gy+S*.03,S*.012,14,'ffeedd','d89aa0','fff8ea'); ice(c,ex,ey,rx,ry,'fff0dc','e09aa8','fff8ee',5); [(c.rectangle(X-4,tp,8,S*.18),col(c,'6a3a5a'),c.fill()) for X in PS]; [wire(c,p,'6a3a5a') for p in sw]
    cm.put(fr,Y('d2',lambda:lay(g)),.7); [bulbs(fr,cm,.7,p,t,e=e) for p in sw]; tr=S*V(.46,.44); hands_(fr,cm,.7,W*V(.80,.76),gy+S*.02-tr*.665,tr*.082,40)
    streaks(fr,cm,.7,[(W*V(.30,.5),'fff0b0')],ey-ry,ry*1.8,.45)
    for k in range(V(6,4)):
        o=k/V(6,4); a=-t*.38+o*6.28; X=ex+rx*.78*math.cos(a); Yy=ey-ry*.18+ry*.62*math.sin(a)
        if math.sin(a)>.25: continue
        s=S*(.15+.05*math.sin(a)); act(fr,cm,.7,X,Yy,s,lambda c:wc(c,('he','she')[k%2],f=1 if math.sin(a)>0 else -1,**glide(t*1.1+k),pal=dict(top=('a8587c','7a5a94','c87a6a')[k%3],top2=('844066','5c4478','a05a58')[k%3],scarf='ffe0c0',scarf2='e0b098',hat=('ffd0a0','d890a0','a87aa8')[k%3])),rim='fff0c0',shade=('d07a80',.25))
    hh=S*V(.40,.40); wob=math.sin(t*5.2); gx=ez((t-19)/7)   # she wobbles in, he glides in from the right
    shx=W*V(.20,.12)+W*V(.17,.22)*gx; hx_=W*V(1.10,1.25)-W*V(.47,.62)*ez((t-20.5)/6.4); gyy=ey+ry*.52
    act(fr,cm,1,shx,gyy,hh,lambda c:(shade(c,20,.35,'8a4060'),wc(c,'she',feet=((-6-2*wob,-6-max(0,wob)*3,.1*wob),(5+2*wob,-6-max(0,-wob)*3,-.1*wob)),lean=6*wob,tilt=-6*wob,front=(20,-72-9*wob),back=(-19,-72+9*wob),hip=1.5,wv=2*wob)),rim='fff0c0',side=-1,shade=('e08a80',.10))
    act(fr,cm,1,hx_,gyy+S*.01,hh*1.03,lambda c:(shade(c,20,.35,'8a4060'),wc(c,'he',f=-1,**glide(t*.95),wv=1.5*math.sin(t*4),tail=(-17,1))),rim='fff0c0',side=-1,shade=('e08a80',.10))
    confetti(fr,t,V(44,34),11,90,26,8); snow(fr,t,90,'fff0dc'); 
    if t<20.3:   # star-shaped window opens from the paper star
        k=ez((t-18.7)/1.5)**1.6; m=np.zeros((H,W),np.uint8); R=S*.12+W*V(1.9,3.2)*k; X0,Y0=W*V(.42,.48),H*V(.62,.66); P=np.int32([(a*16,b*16) for a,b in spts(X0+(cx-X0)*k,Y0+(H*.5-Y0)*k,R,.18+.5*k,1,.5)]); cv2.fillPoly(m,[P],255,cv2.LINE_AA,4); o=s_fall(min(t,18.69))[0]; mm=m[...,None].astype(np.float32)/255; fr=np.clip(fr*mm+o*(1-mm),0,255).astype(np.uint8); cv2.polylines(fr,[P],True,bgr('fff0b8'),6,cv2.LINE_AA,4)
    return fr,e
# ---- 5 "First time here?"
def s_first(t):
    fr=base(); e=M.level(t); q=(t-27.2)/7.7; cm=Cam(1.02+.12*ez(q),fx=cx,fy=H*V(.45,.55)); cm.put(fr,Y('e0',lambda:sky([(0,'7a3f72'),(.35,'c8647a'),(.6,'f7a07a'),(.8,'ffd08c'),(1,'ffe8b8')])),.05); bokeh(fr,t,6,50,.06,.62,('fff0b8','ffd08a','ffb0a0','ffe0c8'),.62,V(1.7,1.7)); iy=H*V(.74,.70)
    sw=[swag(-W*.05,H*V(.10,.20),W*.42,H*V(.14,.22),S*.09,V(9,7)),swag(W*.42,H*V(.14,.22),W*1.05,H*V(.07,.19),S*.10,V(10,7))]
    def g(c): c.rectangle(-PX,iy,LW,LH); lin(c,0,iy,0,H+PY,[(0,'fff0dc',1),(.4,'f0b0a8',1),(1,'b86a8a',1)]); c.fill(); rrect(c,-PX,iy-S*.05,LW,S*.055,S*.02); col(c,'fffaf0'); c.fill(); r=np.random.default_rng(3); [(c.move_to(x:=r.uniform(-PX,W+PX),y:=iy+S*.03+r.random()*S*.3),c.curve_to(x+S*.1,y-S*.02,x+S*.2,y-S*.02,x+S*.32,y+S*.01),c.set_line_width(2.4),col(c,'ffffff',.4),c.stroke()) for _ in range(26)]; [wire(c,p,'8a4a66') for p in sw]
    cm.put(fr,Y('e1',lambda:lay(g)),.6); [bulbs(fr,cm,.6,p,t,r=.013,e=e,g=4.5) for p in sw]
    hh=S*V(.74,.62); gy=H*V(.995,.86); near=ez((t-28.6)/2.0); wb=math.sin(t*4.6)*(1-ez((t-32.2)/.8)); tk=ez((t-32.0)/.7); d=S*V(.245,.20)+S*.06*(1-near); br=math.sin(t*1.6)
    of=(19,-74+br*.6) ; sh_=(17+3*tk,-73+7*wb*(1-tk)+3*(1-tk))
    act(fr,cm,1,cx-d,gy,hh,lambda c:(shade(c,20,.35,'8a4060'),wc(c,'she',feet=((-6,-6-max(0,wb)*2,0),(4,-6-max(0,-wb)*2,0)),hip=1.5,lean=5*wb+2,tilt=-4*wb+4*tk,front=sh_,back=(-16+12*tk,-70+7*wb+10*tk),wv=1.4*br)),rim='fff2c4',side=1,shade=('e08a80',.06))
    act(fr,cm,1,cx+d,gy,hh*1.04,lambda c:(shade(c,20,.35,'8a4060'),wc(c,'he',f=-1,front=of if near>.2 else (12,-62),back=(-4,-58),lean=5+br*.5,tilt=6+br,wv=1.4*br,tail=(-14,5))),rim='fff2c4',side=-1,shade=('e08a80',.06))
    x,y=cm.pt(cx+S*.004,gy-hh*.74); glow(fr,x,y,int(S*.22),'ffe0a0',.5*tk)
    for k,(s,o) in enumerate(((1,0),(-1,.9),(1,1.8))):   # breath
        g=((t+o)%2.7)/1.6
        if g<1: glow(fr,cx+s*(d-S*V(.10,.085))-s*S*.10*g,cm.pt(0,gy-hh*V(.98,.98))[1]-S*.03*g,int(S*(.03+.05*g)),'fff6ea',.38*math.sin(math.pi*g))
    confetti(fr,t,V(46,34),13,120,-20,11); snow(fr,t,80,'fff4e4',big=1.4); return fr,e
# ---- 6 the streetcar
def s_car(t):
    fr=base(); e=M.level(t); go=max(0,t-41.2); mv=(go**2.1)*S*.16; q=(t-34.9)/9.5; cm=Cam(1.12-.10*ez(q),fx=cx,fy=H*.7); nightsky(fr,cm,'f',cy=V(.46,.42),ox=q*20); gy=H*V(.80,.77)
    cm.put(fr,Y('f1',lambda:lay(lambda c:gables(c,gy-S*.05,61,S*.17,S*.25,S*.22,S*V(.36,.42),WL,RF,SN,WN,lit=.5))),.5)
    cm.put(fr,Y('f2',lambda:lay(lambda c:(snowbank(c,gy-S*.03,S*.008,21,'b8c8f4','8094d8'),))),.8)
    w,h=S*V(1.55,1.30),S*V(.46,.44); x0=cx-w*.5+S*V(.10,.06); y0=gy-h*.98; o=ez((t-34.6)/.4)*(1-ez((t-39.2)/1.1)); dr=(.41,.59)
    body=Y('fb',lambda:patch(w+4,h,lambda c:(streetcar(c,w,h,door=dr),skirt(c,w,h),[(col(c,'7a4a6a',.75),c.arc(w*(.07+.079*k),h*.36,h*.045,0,7),c.fill(),smooth(c,[(w*(.07+.079*k)-h*.08,h*.46),(w*(.07+.079*k)-h*.06,h*.42),(w*(.07+.079*k),h*.40),(w*(.07+.079*k)+h*.06,h*.42),(w*(.07+.079*k)+h*.08,h*.46)]),c.fill()) for k in (1,3,9,11)])))
    X,Yy=cm.pt(x0+mv,y0,1); z=cm.z; bw=cv2.resize(body,None,fx=z,fy=z,interpolation=cv2.INTER_LINEAR); paste(fr,bw,X,Yy); glow(fr,X+w*z*.5,Yy+h*z*.45,int(S*.42),'ffc873',.30)
    mx=X+w*z*.5; fy_=Yy+h*z*.85; hh=h*.655
    if X<W: 
        dyn(fr,mx,fy_-hh*z*.5,w*z*.17,hh*z*1.06,lambda c:(c.rectangle(-w*z*.085,-hh*z*.6,w*z*.17,hh*z*1.13),c.clip(),c.translate(0,hh*z*.5),c.scale(hh*z/100,hh*z/100),wc(c,'he',f=-1,x=3,front=(13+2*o,-72-14*(1-o)) if t>38.6 else (14,-70),back=(-2,-58),skate=False,tilt=3,lean=3,tail=(-9,12))))
        dyn(fr,mx,Yy+h*z*.5,w*z*.55,h*z*1.05,lambda c:(c.translate(-w*z*.5,-h*z*.5),c.scale(z,z),c.rectangle(w*.32,0,w*.36,h*.86),c.clip(),doors(c,w,h,dr,o)))
        glow(fr,X+w*z*.985,Yy+h*z*.66,int(S*.20),'fff0c0',.7); cv2.circle(fr,(int(X+w*z*.985),int(Yy+h*z*.66)),int(S*.012),(230,250,255),-1,cv2.LINE_AA) if X+w*z*.985<W-20 else None
        addpoly(fr,[(mx-w*z*.09,fy_),(mx+w*z*.09,fy_),(mx+w*z*.17,H*1.0),(mx-w*z*.20,H*1.0)],'ffc873',.10+.32*o,9)
    def fg(c):
        c.rectangle(-PX,gy-S*.006,LW,S*.020); col(c,'5a6cb8'); c.fill(); c.rectangle(-PX,gy-S*.006,LW,3); col(c,'dfe8ff'); c.fill(); snowbank(c,gy+S*.045,S*.008,27,'eaf0ff','7f94d8'); lamppost(c,W*V(.115,.09),gy+S*.10,S*V(.56,.56))
        for k in range(26): u=k/25; c.save(); c.translate(W*V(.20,.05)+W*V(.21,.28)*u,H*V(.965,.925)-S*.03*u+((-1)**k)*S*.008); c.scale(1,.4); c.arc(0,0,S*.010,0,7); c.restore(); col(c,'8ea4e4',.8); c.fill()
    cm.put(fr,Y('f3',lambda:lay(fg)),1); x,y=cm.pt(W*V(.115,.09),gy+S*.10-S*.51); glow(fr,x,y,int(S*.34),'ffd08a',.65)
    px=W*V(.425,.40); rch=ez((t-39.0)/.8); s=math.sin(t*1.3); run=ez((t-41.2)/1.6); act(fr,cm,1,px+S*.10*run,H*V(.975,.935),S*V(.50,.50),lambda c:(shade(c,20,.4),bk(c,'she',skate=False,hands=((-12,-49),(13+3*rch,-49-46*rch*(1-.25*run))),lean=2*rch,tilt=4,wv=1.5*s,flap=2*run+.6*s,tail=(-7,18))),rim='ffd89a',side=1,k=1)
    snow(fr,t,190); flakes(fr,t,8,a=.18); 
    if go>.4: r=np.random.default_rng(5); [glow(fr,X+w*z*r.uniform(-.2,.3)-S*.2*r.random(),gy-S*.02-S*.10*r.random(),int(S*.06),'e8f0ff',.22*min(1,go)) for _ in range(9)] if X<W*1.2 else None
    return fr,e
# ---- 7 the golden trail
def s_trail(t):
    fr=base(); e=M.level(t); q=(t-44.4)/7.8; b=beat(t); gy=H*V(.80,.77); u=(t-44.4); cm=Cam(1.04+.05*ez(q)+.008*M.kick(t),fx=cx,fy=H*.7); nightsky(fr,cm,'g',[(0,'16206a'),(.3,'3f48a8'),(.5,'8a64b4'),(.68,'ee9a9e'),(1,'ffc890')],240,8,CT,V(.44,.42),ox=-q*50)
    def roll(k,fn,sp,yy,a=1):   # endless street
        im=Y(k,fn); x=-(u*sp)%im.shape[1]; o=im.shape[1]
        for j in range(-1,int(W/o)+2): paste(fr,im,x+j*o,yy)
    ww=int(S*2.4)
    def strip(seed,h0,h1,walls,rf,sn,hgt,sz):
        def f():
            s,c=surf(ww,hgt); st=C.Context(s); gables(c,hgt,seed,S*sz,S*sz*1.5,h0,h1,walls,rf,sn,WN,x0=S*.02,x1=ww-S*sz*1.2,lit=.7); s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(int(hgt),-1,4)[:,:ww].copy()
        return f
    roll('g1',strip(71,S*.16,S*.28,('5a62ae','6a66b0','7a6cb0'),'3a4590','b9c8f4',S*.62,.15),S*.10,gy-S*.60); roll('g2',strip(75,S*.16,S*V(.30,.34),WL,RF,SN,S*.72,.24),S*.26,gy-S*.70)
    cm.put(fr,Y('g3',lambda:lay(lambda c:snowbank(c,gy,S*.004,31,'e6eeff','7f92d8'))),0)
    P=Y('g4',lambda:patch(S*.3,S*.62,lambda c:lamppost(c,S*.15,S*.62,S*.60)))
    for k in range(-1,5): x=(k*S*.95-(u*S*.42)%(S*.95)); paste(fr,P,x,gy-S*.555); glow(fr,x+S*.15,gy-S*.555+S*.07,int(S*.28),'ffd08a',.6); addpoly(fr,[(x+S*.0,gy+S*.10),(x+S*.30,gy+S*.10),(x+S*.36,gy+S*.16),(x-S*.06,gy+S*.16)],'ffd08a',.22,9)
    for sd,sp in ((3,.42),(8,.42)):
        T_=Y(f'gp{sd}',lambda:patch(S*.34,S*.44,lambda c:pine(c,S*.17,S*.44,S*.42,seed=sd))); x=(sd*S*.37-(u*S*sp))%(S*2.6)-S*.4; paste(fr,T_,x,gy-S*.37)
    px,hh=W*V(.62,.60),S*V(.60,.62); py=H*V(.955,.90); ph=b*1.0; s=math.sin(math.pi*ph); bob=abs(math.cos(math.pi*ph))
    r=np.random.default_rng(9); X0,Y0=px-hh*.05,py-hh*.42   # the trail pours out of her pocket
    pts=[]
    for k in range(60): v=k/59; pts.append((X0-v*(W*V(.70,.72)),Y0-S*(.02+.16*v)-S*.055*math.sin(v*7-t*2.6)*v**.6))
    for k,(x,y) in enumerate(pts): v=k/59; glow(fr,x,y,int(S*(.035+.065*v)),G,.26*(1-v*.65))
    for k in range(V(190,150)):
        v=((r.random()+t*.16*(1+.3*r.random()))%1); i=v*59; a=pts[int(i)]; y=a[1]+r.normal(0,S*.05)*v**.7; x=a[0]+r.normal(0,8); f=math.sin(t*(4+3*r.random())+k); sz=S*(.008+.011*r.random()); hs=GH[k%5]; bb=.55+.45*abs(f)
        if k%4==0: p_=spts(x,y,sz*1.5,t+k,max(.2,abs(f)))
        else: p_=[(x-sz*abs(f)-1,y-sz*.6),(x+sz*abs(f)+1,y-sz*.4),(x+sz*abs(f),y+sz*.6),(x-sz*abs(f),y+sz*.4)]
        cv2.fillPoly(fr,[np.int32([(a_*16,b_*16) for a_,b_ in p_])],tuple(int(z*bb) for z in bgr(hs)),cv2.LINE_AA,4)
    act(fr,cm,0,px,py,hh,lambda c:(shade(c,20,.4),wc(c,'she',**{**step(ph),'front':(2-3*s,-55-2*bob)},lean=7,tilt=-5+2*s,flap=2.5+1.5*s,tail=(-17,-1),wv=2.5*math.sin(t*5),hair=(-9-2*s,18))),rim='ffd890',side=-1,k=1); x,y=px-hh*.05,py-hh*.46; glow(fr,x,y,int(S*.13),G,.75+.25*M.kick(t)); star(fr,x-S*.012,y-S*.020,S*.020,t,1,g=.7)
    snow(fr,t,170,wind=-90); flakes(fr,t,7,a=.16); return fr,e
# ---- 8 three, two, one
FA=FW(3,54.0,60.6,.24,.08,.92,.08,.40,.20,.34)
def s_glow(t):
    fr=base(); e=M.level(t); q=(t-52.2)/8.1; cm=Cam(1.0+.12*ez(q),fx=cx,fy=H*V(.35,.5)); nightsky(fr,cm,'h',[(0,'141a5c'),(.35,'3c3f9e'),(.58,'8a5cae'),(.78,'f0929a'),(1,'ffc890')],260,8,None); fireworks(fr,t,[f if not VERT else (f[0],f[1]*.9+H*.04,f[2],*f[3:]) for f in FA]); gy=H*V(.80,.74); th=S*V(.86,.88); tx=cx; lit=ez((t-54.0)/.8)
    cm.put(fr,Y('h1',lambda:lay(lambda c:gables(c,gy,81,S*.17,S*.24,S*.15,S*.26,WL,RF,SN,WN,lit=.85))),.35); cm.put(fr,Y('h2',lambda:lay(lambda c:tower(c,tx,gy+S*.08,th,'6470c4','404c9a','2a3478',SN))),.5); hands_(fr,cm,.5,tx,gy+S*.08-th*.665,th*.082,3*(1-ez((t-52.3)/1.8)),lit=lit)
    x,y=cm.pt(tx,gy+S*.08-th*.665,.5); glow(fr,x,y,int(S*.5),'ffd080',.25*lit)
    for s_,a,b in (('3',L[9][0][1],L[9][1][1]),('2',L[9][1][1],L[9][2][1]),('1',L[9][2][1],L[9][2][1]+.75)): numb(fr,s_,cx+S*V(-.42,0),H*V(.32,.235),S*.30,t,a,b+.1)
    B=beat(t); 
    for r_ in range(3):   # crowd clapping, rows
        s=S*(.040+.018*r_); yy=H*V(.76,.72)+S*(.055*r_+.02*r_*r_); sh=('4a5aa8','34428a','202c66')[r_]; k=int(B*2+r_)%2
        P=[Y(f'h{r_}{j}',lambda:lay(lambda c:crowd(c,yy,s,90+r_,sh,'ffd9a0',up=.75,arms=(.35,.95)[j]))) for j in (0,1)]; cm.put(fr,P[k],1.0+.1*r_)
    sep=ez((t-56.4)/3.2); hh=S*V(.56,.56); gyy=H*V(1.07,.965); s=math.sin(t*2); dx=S*V(.085,.075)+S*V(.34,.24)*sep; rc=ez((t-56.6)/.6)
    act(fr,cm,1.2,cx-dx,gyy,hh,lambda c:bk(c,'she',skate=False,hands=((-12,-52),(13+3*rc,-50-22*rc)) if rc>0 else ((-14,-100+3*s),(12,-52)),tilt=6*sep+2*s,lean=-2+5*sep,wv=s),rim='ffe0a0',side=1,k=1)
    act(fr,cm,1.2,cx+dx,gyy,hh*1.04,lambda c:bk(c,'he',skate=False,hands=((-13-3*rc,-50-22*rc),(13,-50)) if rc>0 else ((-12,-52),(15,-101-3*s)),tilt=-6*sep-2*s,lean=2-5*sep,wv=s,tail=(5,20)),rim='ffe0a0',side=-1,k=1)
    if sep>.12:   # the crowd closes between them
        s=S*.075; k=int(B*2)%2; P=[Y(f'hz{j}',lambda:patch(S*1.0,S*.60,lambda c:crowd(c,S*.30,s,95,'18215a','ffd9a0',x0=S*.10,x1=S*.92,up=.8,arms=(.3,.95)[j]))) for j in (0,1)]; w=int(S*(.06+V(.52,.36)*sep)); p=P[k]; p=p[:,p.shape[1]//2-w//2:p.shape[1]//2+w//2]; f_=np.clip(np.minimum(np.arange(p.shape[1]),np.arange(p.shape[1])[::-1])/(S*.02),0,1)[None,:,None]; paste(fr,(p*f_).astype(np.uint8),cx-p.shape[1]/2,H*V(.72,.73))
    confetti(fr,t,V(130,95),21,190,14,10,a=1,y1=.95) if t>54.6 else None; snow(fr,t,60); return fr,e
# ---- 9 one gold star, one year old
def s_hold(t):
    fr=base(); e=M.level(t); q=(t-60.3)/7.8; cm=Cam(1.0+.08*ez(q),dx=-14+28*q,fx=cx,fy=H*.5); nightsky(fr,cm,'i',[(0,'0a1444'),(.5,'24408e'),(.8,'5a74bc'),(1,'a59ad0')],500,17,CT,V(.92,.80),ox=q*40); mx,my,R=W*V(.735,.62),H*V(.36,.27),S*V(.27,.27); x,y=cm.pt(mx,my,.1); glow(fr,x,y,int(R*2.5),'cfe0ff',.5); cv2.circle(fr,(int(x),int(y)),int(R),bgr('f4f3e4'),-1,cv2.LINE_AA)
    for a,b,r in ((-.35,-.2,.18),(.25,.35,.24),(.4,-.35,.12),(-.2,.45,.11),(.02,-.05,.10)): cv2.circle(fr,(int(x+a*R),int(y+b*R)),int(r*R),bgr('e2e2dc'),-1,cv2.LINE_AA)
    r=np.random.default_rng(2)
    cm.put(fr,Y('i3',lambda:lay(lambda c:[pine(c,W*X,H*V(1.06,.80)+S*.1,S*h) for X,h in (((-.02),.62),(.09,.42),(.93,.50),(1.02,.72),(.83,.34))])),.6)
    bob=S*.010*math.sin(t*1.5); hx_,hy=W*V(.46,.46),H*V(.70,.66)+bob; Lm=S*V(.30,.30); X,Yy=cm.pt(hx_,hy); k=M.kick(t); sx,sy=X+Lm*.22,Yy-Lm*1.02-S*.02-S*.012*math.sin(t*2.2)
    glow(fr,sx,sy,int(S*.55),'ffb84a',.40+.2*e)
    dyn(fr,X-Lm*.9,Yy+Lm*.62,Lm*6.0,Lm*4.4,lambda c:(c.translate(Lm*.9,-Lm*.62),c.rotate(-.42),mitten(c,*MITTS,L=Lm*.95,thumb=1)))
    rr=Lm*.66; star(fr,sx,sy,rr*(1+.03*k),.16*math.sin(t*1.1),.55+.45*math.cos(t*1.25)); 
    for j,(a,b) in enumerate(((.5,-.5),(-.6,.1),(.2,.62))): twinkle(fr,sx+a*rr,sy+b*rr,rr*.5,max(0,math.sin(t*2.6+j*2.1))**8)
    for j in range(12): a=j/12*6.283+t*.35; rad_=rr*(1.9+.25*math.sin(t*2+j)); glow(fr,sx+math.cos(a)*rad_,sy+math.sin(a)*rad_*.9,int(S*.014),'ffe6a0',.65)
    snow(fr,t,170,big=1.3); flakes(fr,t,9,a=.2); return fr,e
# ---- 10 the hill above the town
def s_hill(t):
    fr=base(); e=M.level(t); q=(t-68.1)/9.4; cm=Cam(1.15-.13*ez(q),dy=S*.04*(1-ez(q)),fx=W*V(.45,.5),fy=H*.62); nightsky(fr,cm,'j',cy=V(.40,.38),ox=q*30); hz=H*V(.50,.47)
    def far(c):
        for k,(y,h,a) in enumerate(((0,.13,'7a86cc'),(.035,.09,'93a0dc'))): c.move_to(-PX,hz+S*y); r=np.random.default_rng(k+4); [c.line_to(-PX+LW*i/14,hz+S*y-S*h*r.uniform(.2,1)) for i in range(15)]; c.line_to(W+PX,H); c.line_to(-PX,H); c.close_path(); col(c,a); c.fill()
        c.rectangle(-PX,hz+S*.03,LW,LH); lin(c,0,hz,0,H,[(0,'a9b8ec',1),(1,'6f83cc',1)]); c.fill()
    cm.put(fr,Y('j1',lambda:lay(far)),.25); rk=(W*V(.60,.56),hz+S*V(.245,.27))
    def twn(c):
        r=np.random.default_rng(7)
        for row in range(6):
            y=hz+S*(.065+.052*row+.004*row*row); s=S*(.036+.011*row); x=-PX+r.uniform(0,s)
            while x<W+PX:
                w=s*r.uniform(.9,1.3); d=math.hypot((x+w/2-rk[0])/(S*V(.22,.20)),(y-S*.01-rk[1])/(S*.075))
                if d>1.05 and r.random()<.80: gables(c,y,int(r.integers(9999)),w,w*1.01,s*.55,s*.95,WL,RF,SN,WN,x0=x,x1=x+1,lit=.8,deep=s*.5)
                elif d>1.1: pine(c,x+w/2,y+s*.05,s*1.6)
                x+=w*1.22
        ice(c,rk[0],rk[1],S*V(.17,.16),S*.052)
        tower(c,rk[0]+S*V(.24,.20),rk[1]+S*.02,S*.24,'6470c4','404c9a','2a3478',SN)
    cm.put(fr,Y('j2',lambda:lay(twn)),.5); x,y=cm.pt(*rk,.5); glow(fr,x,y,int(S*.34),'ffe2a0',.55+.2*e); hands_(fr,cm,.5,rk[0]+S*V(.24,.20),rk[1]+S*.02-S*.24*.665,S*.02,60,lit=-1.2)
    r=np.random.default_rng(12)
    for k in range(46): X,Yy=cm.pt(r.uniform(0,W),hz+S*r.uniform(.06,.42),.5); glow(fr,X,Yy,int(S*.020),'ffcf80',.35+.25*math.sin(t*1.3+k))
    hx_=W*V(.235,.30); hy=H*V(.90,.84)
    def hill(c):
        c.move_to(-PX,hy-S*.03); c.curve_to(W*V(.12,.15),hy-S*.045,W*V(.32,.45),hy-S*.02,W*V(.52,.75),hy+S*.14); c.curve_to(W*V(.70,.9),hy+S*.24,W,hy+S*.26,W+PX,hy+S*.26); c.line_to(W+PX,H+PY); c.line_to(-PX,H+PY); c.close_path(); lin(c,0,hy-S*.05,0,H+PY,[(0,'f0f5ff',1),(1,'7f94dc',1)]); c.fill(); pine(c,W*V(.02,.00),hy+S*.03,S*.60,seed=2); pine(c,W*V(.095,.10),hy+S*.05,S*.40)
    a0=cm.pt(hx_,hy-S*.24,1); a1=cm.pt(*rk,.5); gr=ez((t-68.3)/3.4)   # a golden path down to the ice
    cm.put(fr,Y('j3',lambda:lay(hill)),1); hh=S*V(.50,.50); s=math.sin(t*1.4)
    for k in range(70):
        v=k/69
        if v>gr: break
        x=a0[0]+(a1[0]-a0[0])*v+S*.09*math.sin(v*6.2)*(1-v*.5); y=a0[1]+(a1[1]-a0[1])*v-S*.17*math.sin(math.pi*v)+S*.012*math.sin(v*18-t*3); glow(fr,x,y,int(S*(.070-.036*v)),G,.46+.12*math.sin(t*4-v*16))
        if k%3==0: rr=S*(.020-.011*v); cv2.fillPoly(fr,[np.int32([(p*16,u*16) for p,u in spts(x+S*.012*math.sin(k*3),y+S*.012*math.cos(k*5),rr,t+k,max(.25,abs(math.sin(t*3+k))))])],bgr('ffe6a0'),cv2.LINE_AA,4)
    act(fr,cm,1,hx_,hy-S*.005,hh,lambda c:(shade(c,20,.35),bk(c,'she',skate=False,hands=((-12,-49),(12,-57)),wv=2*s,tail=(-16,8),flap=-2-1.2*s,hair=(-7-s,17),tilt=4)),rim='ffd890',side=1,k=1)
    snow(fr,t,170,wind=-40); flakes(fr,t,7,a=.16); return fr,e
# ---- 11 double knots, cocoa
def skate(c,h='fff4e6',h2='d8c8d8',lace=0,sole='7a4a4a'):
    """big figure skate, units 100 = height, heel at -28, toe right; lace 0..1 = tied"""
    c.move_to(-26,-92); c.curve_to(-10,-97,6,-96,14,-90); c.curve_to(13,-70,14,-56,20,-46); c.curve_to(34,-36,58,-34,64,-20); c.curve_to(66,-12,64,-8,62,-6); c.line_to(-30,-6); c.curve_to(-34,-30,-24,-46,-28,-66); c.close_path(); lin(c,-30,0,60,0,[(0,h2,1),(.45,h,1),(1,h,1)]); c.fill()
    c.move_to(-26,-92); c.curve_to(-10,-97,6,-96,14,-90); c.line_to(13,-82); c.curve_to(4,-88,-12,-89,-27,-84); c.close_path(); col(c,'e0445c'); c.fill()
    smooth(c,[(-34,-7),(64,-7),(65,-2),(40,-1),(8,-3),(-8,2),(-33,2)]); col(c,sole); c.fill()
    col(c,'b8c8ee'); [(c.rectangle(x,-1,5,10),c.fill()) for x in (-22,38)]; c.move_to(-36,10); c.line_to(56,10); c.curve_to(66,10,70,4,68,-1); c.set_line_width(4.6); col(c,'e4edff'); c.stroke(); c.move_to(-36,11.6); c.line_to(58,11.6); c.set_line_width(1.2); col(c,'8fa4d8'); c.stroke()
    E=[(12,-82),(12.5,-73),(14,-63),(18,-53),(27,-44)]
    for i,(x,y) in enumerate(E):
        c.arc(x-9,y+2,1.5,0,7); col(c,'a88a9a'); c.fill()
        if i<4: X,Y2=E[i+1]; c.move_to(x-9,y+2); c.curve_to(x-2,y+1,X+1,Y2-2,X+1,Y2); c.move_to(x+1,y); c.curve_to(x-2,y+4,X-6,Y2,X-9,Y2+2); c.set_line_width(2.2); col(c,'e0445c'); c.stroke()
    if lace>0:
        k=lace; kx,ky=9,-84
        for s in (-1,1): c.move_to(kx,ky); c.curve_to(kx+s*16*k,ky-18*k,kx+s*30*k,ky-2*k,kx+s*3,ky+2); c.set_line_width(2.8); col(c,'e0445c'); c.stroke(); c.move_to(kx,ky); c.curve_to(kx+s*8,ky+12*k,kx+s*13*k,ky+20*k,kx+s*(12+3*math.sin(k*9))*k,ky+30*k); c.stroke()
        c.arc(kx,ky,4.2,0,7); col(c,'b52f4c'); c.fill()
def s_lace(t):
    fr=base(); e=M.level(t); q=(t-77.5)/4.3; cm=Cam(1.03+.09*ez(q),dx=-20+30*q,fx=cx,fy=H*.6); cm.put(fr,Y('k0',lambda:sky(NT)),.05); bokeh(fr,t,14,56,.06,.62,a=.7,s=V(1.7,1.9)); by=H*V(.80,.74)
    def bn(c):
        c.rectangle(-PX,by-S*.50,LW,S*.05); 
        c.new_path(); c.rectangle(-PX,by+S*.012,LW,LH); lin(c,0,by,0,H+PY,[(0,'5a3a50',1),(1,'241a40',1)]); c.fill()
        for k in range(3): rrect(c,-PX,by+k*S*.052,LW,S*.046,S*.008); lin(c,0,by+k*S*.052,0,by+k*S*.052+S*.046,[(0,('d89a72','b87a62','96605a')[k],1),(1,('b87a62','96605a','744858')[k],1)]); c.fill()
        c.move_to(-PX,by+2); c.curve_to(W*.02,by-S*.05,W*V(.10,.06),by-S*.04,W*V(.17,.14),by+4); c.close_path(); col(c,'f4f8ff'); c.fill(); c.move_to(W*V(.85,.9),by+4); c.curve_to(W*.92,by-S*.04,W,by-S*.05,W+PX,by+2); c.close_path(); c.fill()
    cm.put(fr,Y('k1',lambda:lay(bn)),1); u=S*V(.0058,.0050); z=cm.z; ti=ez((t-78.0)/.8); pull=1+.06*math.sin((t-78.8)*9)*math.exp(-3*max(0,t-78.8))
    for i,(X,l) in enumerate(((W*V(.30,.22),1),(W*V(.535,.60),ti*pull))):
        x,y=cm.pt(X,by-11*u+ (S*.02 if i else 0)); dyn(fr,x,y,u*230,u*250,lambda c:(c.scale(u*z,u*z),c.translate(0,0),skate(c,lace=max(.05,l))))
    x,y=cm.pt(W*V(.535,.60)+9*u,by+S*.02-95*u); 
    if ti<1 or t<79.6:   # mittens pulling the bow tight
        k=ez((t-78.0)/.8)*(1-ez((t-79.2)/.6)); [dyn(fr,x+s*S*(.10+.10*k),y-S*.02*k,S*1.7,S*1.3,lambda c:(c.scale(-s,1),c.rotate(.2 if s<0 else -.42),mitten(c,*MITTS,L=S*.105)),a=1-ez((t-79.3)/.5)) for s in (-1,1)] if k>.02 else None
    mx=W*V(.79,.50) if not VERT else W*.84; mu=S*V(.13,.115)
    if True:
        x,y=cm.pt(mx,by); dyn(fr,x,y-mu*.62,mu*3,mu*2.2,lambda c:(c.arc(mu*.62*z,0,mu*.27*z,0,7),c.set_line_width(mu*.13*z),col(c,'2c8f6a'),c.stroke(),smooth(c,[(-mu*.55*z,-mu*.6*z),(mu*.55*z,-mu*.6*z),(mu*.52*z,mu*.5*z),(mu*.4*z,mu*.62*z),(-mu*.4*z,mu*.62*z),(-mu*.52*z,mu*.5*z)]),lin(c,-mu*.5,0,mu*.5,0,[(0,'1f7a58',1),(.6,'3fbf88',1),(1,'2c9a6c',1)]),c.fill(),gstar(c,0,mu*.05*z,mu*.24*z,.1),c.save(),c.translate(0,-mu*.56*z),c.scale(1,.2),c.arc(0,0,mu*.50*z,0,7),c.restore(),col(c,'5a2c2a'),c.fill(),[(c.arc(a*mu*z,-mu*(.60+b)*z,mu*.10*z,0,7),col(c,'fff6ea'),c.fill()) for a,b in ((-.18,.03),(.06,.07),(.24,.01))]))
        steam(fr,t,x,y-mu*1.25,S*.34,8,.34,'fff2e4',size=.06)
    snow(fr,t,120,big=1.4); flakes(fr,t,7,a=.2); return fr,e
# ---- 12 round and round
def s_round(t):
    fr=base(); e=M.level(t); q=(t-81.75)/8.05; b=beat(t); cm=Cam(1.12-.09*ez(q),dx=V(-40,-20)+V(80,40)*q,fx=cx,fy=H*.66); nightsky(fr,cm,'l',cy=V(.40,.40),ox=q*30); gy=H*V(.50,.48); th=S*V(.50,.50); tx=W*V(.27,.30)
    ex,ey,rx,ry=cx,H*V(.725,.66),W*V(.47,.62),H*V(.225,.15); PS=[W*V(.0,-.05),W*V(.33,.32),W*V(.66,.68),W*V(1.0,1.05)]; tp=gy-S*.12; sw=[swag(PS[k],tp,PS[k+1],tp,S*.05,V(10,7)) for k in range(3)]; bx=W*V(.62,.70); bw=S*V(.40,.34)
    def g(c):
        gables(c,gy,101,S*.13,S*.20,S*.10,S*.19,WL,RF,SN,WN,lit=.75); tower(c,tx,gy+S*.03,th,'6470c4','404c9a','2a3478',SN); [pine(c,W*X,gy+S*.05,S*h) for X,h in ((V(.08,.04),.28),(V(.15,.13),.20),(V(.42,.47),.22),(V(.88,.96),.30),(V(.95,1.04),.22))]
        snowbank(c,gy+S*.035,S*.01,41,'e4ecff','93a8e6'); ice(c,ex,ey,rx,ry,'d8ecff','6c98e2')
        x,y=bx,gy+S*.055; rrect(c,x-bw/2,y-S*.035,bw,S*.045,S*.01); col(c,'8a4a62'); c.fill(); rrect(c,x-bw/2,y-S*.04,bw,S*.012,S*.005); col(c,SN); c.fill(); c.rectangle(x-bw*.44,y-S*.20,bw*.88,S*.165); lin(c,0,y-S*.2,0,y,[(0,'ffd890',.75),(1,'ffb060',.35)]); c.fill()
        for k in range(5): a=x-bw*.44+bw*.88*k/4; c.rectangle(a-4,y-S*.20,8,S*.165); col(c,'fff0dc'); c.fill()
        c.move_to(x-bw*.54,y-S*.195); c.curve_to(x-bw*.3,y-S*.25,x-bw*.1,y-S*.27,x,y-S*.32); c.curve_to(x+bw*.1,y-S*.27,x+bw*.3,y-S*.25,x+bw*.54,y-S*.195); c.close_path(); col(c,'c8445c'); c.fill(); c.move_to(x-bw*.55,y-S*.197); c.curve_to(x-bw*.3,y-S*.262,x-bw*.1,y-S*.285,x,y-S*.33); c.curve_to(x+bw*.1,y-S*.285,x+bw*.3,y-S*.262,x+bw*.55,y-S*.197); c.curve_to(x+bw*.3,y-S*.232,x-bw*.3,y-S*.232,x-bw*.55,y-S*.197); c.close_path(); col(c,'f2f6ff'); c.fill()
        [(c.rectangle(X-4,tp,8,S*.2),col(c,'2a3270'),c.fill()) for X in PS]; [wire(c,p,'2a3270') for p in sw]
    cm.put(fr,Y('l1',lambda:lay(g)),.7); [bulbs(fr,cm,.7,p,t,e=e) for p in sw]; hands_(fr,cm,.7,tx,gy+S*.03-th*.665,th*.082,18); x,y=cm.pt(bx,gy-S*.04,.7); glow(fr,x,y,int(S*.30),'ffc060',.5+.25*e)
    for k in range(4):   # the band
        X=bx-bw*.30+bw*.20*k; act(fr,cm,.7,X,gy+S*.018,S*.125,lambda c:(wc(c,('he','she')[k%2],f=(1,1,-1,-1)[k],skate=False,front=(11,-62+5*math.sin(math.pi*b+k)),back=(9,-52),tilt=6*math.sin(math.pi*b+k),pal=dict(top=('5a3a7a','8a3a5a','3a5a8a','5a3a7a')[k],top2='3a2a5a',hat='ffd56a',hat2='e0a040',scarf='ffe6d0',scarf2='e0b8a0')),(c.save(),c.translate((1,1,-1,-1)[k]*11,-58),c.rotate((1,1,-1,-1)[k]*-.6),smooth(c,[(-6,-4),(0,-6),(7,-3),(7,4),(0,5),(-6,4)]),col(c,('d88a4a','ffd56a','b0643a','ffd56a')[k]),c.fill(),c.rectangle(6,-1,16,2),col(c,'6a3a3a'),c.fill(),c.restore())),rim='ffe0a0')
    for k in range(3):   # notes float up
        g_=((t*.35+k/3)%1); x,y=cm.pt(bx+S*.10*math.sin(k*3+g_*4),gy-S*.27-S*.18*g_,.7); dyn(fr,x,y,S*.08,S*.09,lambda c:(c.arc(-S*.008,S*.018,S*.009,0,7),col(c,'ffe6a8'),c.fill(),c.rectangle(-S*.002,-S*.022,S*.004,S*.04),c.fill(),c.move_to(0,-S*.022),c.curve_to(S*.012,-S*.014,S*.016,-S*.008,S*.010,S*.004),c.set_line_width(S*.004),c.stroke()),a=math.sin(math.pi*g_)*.9)
    streaks(fr,cm,.7,[(W*V(.30,.25),'ffd58a'),(W*V(.62,.70),'ffc66a'),(W*V(.80,.9),'ffe0a0')],ey-ry*.85,ry*1.2,.20)
    N=V(6,4); it=[]
    for k in range(N+1):
        alone=k==N; a=(t-81.75)*(.42 if not alone else .30)+k*6.283/N if not alone else 1.15+(t-81.75)*-.0-.55*math.sin((t-81.75)*.30)*0+(-.35+.09*(t-81.75)); r1=.80 if not alone else .34; it.append((math.sin(a),a,k,alone,r1))
    COL=(('b04a72','4a7ab8'),('5a9a8a','8a5aa8'),('d87a5a','4a5a9a'),('7a4a9a','c86a7a'),('4a8ab0','d89a5a'),('9a5a7a','5a7a5a'))
    for s_,a,k,alone,r1 in sorted(it):
        X=ex+rx*r1*math.cos(a); Yy=ey+ry*.05+ry*r1*math.sin(a); z=1+.28*s_ ; f=-1 if math.sin(a)>0 else 1; hh=S*V(.175,.165)*z
        if alone: hh=S*V(.27,.26); s=math.sin(t*1.2); act(fr,cm,.7,X,Yy,hh,lambda c:(shade(c,22,.4),wc(c,'she',f=1 if int(t*.6)%2 else -1,**{**glide(t*.55,.45),'lean':2},tilt=-3+4*s,wv=1.5*s)),rim='ffd890',side=1,k=1); x,y=cm.pt(X,Yy-hh*.42,.7); glow(fr,x,y,int(hh*.42),G,.28)
        else:
            c1,c2=COL[k%6]; g_=glide(t*1.0+k,.8)
            def two(c): shade(c,30,.35); [wc(c,w_,x=o*f,f=f,**{**g_,**hd},pal=dict(top=h_,top2=mix(h_,'1a1a4a',.35),hat=mix(h_,'ffffff',.45),hat2=mix(h_,'ffffff',.2),scarf=mix(h_,'ffffff',.65),scarf2=mix(h_,'ffffff',.4)),wv=2*math.sin(t*5+k)) for w_,o,h_,hd in (('he',-13,c1,dict(front=(14,-52))),('she',13,c2,dict(back=(-12,-52))))]
            act(fr,cm,.7,X,Yy,hh,two,rim='ffe0b0',wide=3.2)
    snow(fr,t,170); flakes(fr,t,6,a=.15); return fr,e
# ---- 13 the wrong shade of green
def s_scarves(t):
    fr=base(); e=M.level(t); u=t-89.8; q=u/4.2; cm=Cam(1.02+.10*ez(q),fx=W*V(.5,.5),fy=H*V(.40,.5)); cm.put(fr,Y('m0',lambda:sky(NT)),.05); bokeh(fr,t,24,60,.05,.70,a=.6,s=V(1.9,2)); iy=H*V(.90,.84); hh=S*V(.98,.80); s=math.sin(t*1.8)
    cm.put(fr,Y('m1',lambda:lay(lambda c:(c.rectangle(-PX,iy,LW,LH),lin(c,0,iy,0,H+PY,[(0,'cfe2ff',1),(1,'5f86d8',1)]),c.fill()))),.6)
    def passer(k,x,f,d,gr,g2,ct,sz,ph):
        act(fr,cm,d,x,H*V(1.20,.99)+S*.1*(d-1)*2,hh*sz,lambda c:wc(c,('he','she')[k%2],f=f,**glide(ph),pal=dict(top=ct,top2=mix(ct,'101640',.4),hat=mix(ct,'ffffff',.35),hat2=mix(ct,'ffffff',.1),scarf=gr,scarf2=g2,mitt=mix(ct,'101640',.55)),tail=(-34,-2),wv=4*math.sin(t*5+k)),rim='ffe0b0',side=f,k=.9,wide=2.8)
    D=((0,1,.75,'2a9fa8','1c7480','5a4a8a',.80,-.25,.30),(1,-1,.78,'a8c83a','7f9a24','8a4a6a',.82,1.20,-.30),(2,1,.85,'7a8a3a','5a682a','4a5a7a',.86,-.95,.42))
    for k,f,d,g1,g2,ct,sz,x0,sp in D: passer(k,W*x0+u*W*sp*V(1,1.5),f,d,g1,g2,ct,sz,t*1.05+k)
    look=1 if (u%2.1)<1.05 else -1; act(fr,cm,1,W*V(.50,.5),H*V(1.20,.99),hh,lambda c:wc(c,'she',f=look,lean=2,tilt=-3+4*s,front=(8,-66),back=(4,-62),wv=1.5*s),rim='ffd890',side=look,k=1)
    for k,f,d,g1,g2,ct,sz,x0,sp in ((3,-1,1.25,'9fe0c0','74b89a','3a4a8a',1.12,1.55,-.52),(4,1,1.3,'1f5a3a','143f28','7a3a5a',1.15,-1.86,.50)): passer(k,W*x0+u*W*sp*V(1,1.5),f,d,g1,g2,ct,sz,t*1.0+k)
    snow(fr,t,130,big=1.5); flakes(fr,t,8,a=.18); return fr,e
# ---- 14 the last ten of December
def s_clock(t):
    fr=base(); e=M.level(t); q=(t-94.0)/8.1; b=beat(t); cm=Cam(1.0+.16*ez(q),fx=cx,fy=H*V(.42,.30)); nightsky(fr,cm,'n',cy=.75,ox=q*20); x0,y0,R=cx,H*V(.42,.56),S*V(.355,.40)
    if VERT: y0=H*.645
    def tw(c):
        w=R*1.35; c.rectangle(x0-w,-PY,2*w,LH); lin(c,x0-w,0,x0+w,0,[(0,'3a458e',1),(.5,'6470c0',1),(1,'3a458e',1)]); c.fill(); r=np.random.default_rng(3); c.save(); c.rectangle(x0-w,-PY,2*w,LH*2); c.clip()
        for j in range(26):
            for i in range(9): c.rectangle(x0-w+(i+.5*(j%2))*w*.235,-PY+j*S*.07,w*.225,S*.062); col(c,('4e5aac','5663b4','4752a2')[r.integers(3)],.55); c.fill()
        c.restore()
        for s in (-1,1): c.rectangle(x0+s*w-(w*.08 if s>0 else 0),-PY,w*.08,LH); col(c,'2c3678'); c.fill()
        c.arc(x0,y0,R*1.13,0,7); col(c,'2c3678'); c.fill(); c.arc(x0,y0,R*1.06,0,7); col(c,'d8a850'); c.fill(); c.arc(x0,y0,R,0,7); g=C.RadialGradient(x0,y0,0,x0,y0,R); g.add_color_stop_rgba(0,*hx('fff8dc'),1); g.add_color_stop_rgba(1,*hx('ffdf9a'),1); c.set_source(g); c.fill(); clockface(c,x0,y0,R*1.04,None,ink='4a2f4c')
        c.arc(x0,y0,R*1.10,3.75,5.67); c.set_line_width(R*.09); col(c,'f4f8ff'); c.stroke(); rrect(c,x0-R*1.5,y0+R*1.28,R*3,S*.05,S*.01); col(c,'2c3678'); c.fill(); rrect(c,x0-R*1.52,y0+R*1.26,R*3.04,S*.022,S*.011); col(c,'f4f8ff'); c.fill()
    cm.put(fr,Y('n1',lambda:lay(tw)),.8); x,y=cm.pt(x0,y0,.8); z=1+(cm.z-1)*.8; glow(fr,x,y,int(S*.85),'ffcf80',.28+.10*e); sec=int(b)+ez((b-int(b))*4); sa=.75+.0*q+sec/60; sa=(-10-(max(0,16-(sec-int(beat(94.0))))))/60 if True else sa
    mn=1.0*(1-ez(q))*.6+.35
    dyn(fr,x,y,R*2.2*z,R*2.2*z,lambda c:(c.scale(z,z),hand(c,-mn/720,R*.50,R*.055,'3a2440'),hand(c,-mn/60,R*.78,R*.038,'3a2440'),hand(c,sa,R*.84,R*.012,'e0445c',.22),c.arc(0,0,R*.06,0,7),col(c,'e0445c'),c.fill()))
    k=int(b*1.0)%2; s=S*V(.060,.058); yy=H*V(.965,.925); up=ez((t-97.9)/.4); P=[Y(f'n{j}{int(up>.5)}',lambda:lay(lambda c:crowd(c,yy,s,110,'1c2766','ffd9a0',up=.35+.45*(up>.5),arms=(.55,.95)[j]))) for j in (0,1)]; cm.put(fr,P[k],1.15)
    act(fr,cm,1.15,W*V(.24,.26),H*V(1.24,1.09),S*V(.60,.56),lambda c:bk(c,'she',tilt=-4+2*math.sin(t),skate=False),rim='ffd890',side=1,k=1)
    snow(fr,t,190); flakes(fr,t,8,a=.17); return fr,e
# ---- 15 ten, nine, eight
def s_ten(t):
    fr=base(); e=M.level(t); q=(t-102.1)/10; cm=Cam(1.0+.17*ez((t-103)/8),dx=0,fx=W*V(.52,.52),fy=H*V(.62,.72)); cm.put(fr,Y('o0',lambda:sky(DK)),.05); cm.put(fr,Y('o1',lambda:stars(500,29,.6)),.05); hz=H*V(.60,.56)
    def g(c): gables(c,hz+S*.01,121,S*.13,S*.20,S*.06,S*.13,('1c2c66','22346f','1a2a60'),'14204e','6f8cc8',('ffcf80','c89a68'),lit=.35); c.rectangle(-PX,hz,LW,LH); lin(c,0,hz,0,H+PY,[(0,'4a78b8',1),(.35,'1d3f80',1),(1,'081640',1)]); c.fill(); rrect(c,-PX,hz-S*.02,LW,S*.03,S*.012); col(c,'a8c4f0'); c.fill(); r=np.random.default_rng(8); [(c.move_to(x:=r.uniform(-PX,W+PX),y:=hz+S*.04+r.random()**1.4*(H-hz)),c.curve_to(x+S*.12,y-S*.02,x+S*.25,y-S*.02,x+S*.4,y+S*.015),c.set_line_width(1.5+2*r.random()),col(c,'bfe0ff',.22),c.stroke()) for _ in range(40)]
    cm.put(fr,Y('o2',lambda:lay(g)),.5); px=W*V(.50,.42); gy=H*V(.845,.83); X,Yy=cm.pt(px,gy); mt=ez((t-108.4)/1.4)
    addpoly(fr,[(X-S*.06,-20),(X+S*.06,-20),(X+S*(.26+.12*mt),Yy+S*.03),(X-S*.26,Yy+S*.03)],'9fc4ff',.20,12); dyn(fr,X+S*.05*mt,Yy+S*.01,S*(.9+.3*mt),S*.22,lambda c:(c.scale(1,.2),rad(c,0,0,S*(.40+.14*mt),'cfe4ff',.62)))
    ny=H*V(.27,.27); nx=cx+S*V(-.46,0); T=L
    for w_,i,j,e_ in (('10',21,0,106.0),('9',22,0,110.0),('8',23,0,112.2)): numb(fr,w_,nx if not VERT else cx,ny,S*.36,t,L[i][j][1],e_)
    hh=S*V(.52,.52); s=math.sin(t*1.4); lv=ez((t-102.6)/3)*(1-ez((t-106.4)/.4)); tn=t>107.3; hc=ez((t-104.8)/2.0); hx_=px+W*V(.60,.8)*(1-hc)+hh*.45; of=ez((t-109.9)/.6); tp=ez((t-106.1)/.3)*(1-ez((t-107.6)/.4))
    act(fr,cm,1,px,gy,hh,lambda c:(shade(c,22,.5,'020820'),bk(c,'she',hands=((-12,-49),(12+1.5*tp,-52)),tilt=-6+10*tp,lean=-1.5*lv,wv=s,tail=(-5,18)) if not tn else wc(c,'she',f=1,lean=1,tilt=3+2*of,front=(9,-62-6*of),back=(6,-60-5*of),wv=1.2*s)),rim='cfe4ff',side=1,k=1)
    if hc>.01:
        fh=(24,-73) if of>0 else ((22,-60) if tp>.05 or (t>105.9 and t<107.6) else (8,-56)); fh=(fh[0]-0*(1-of),fh[1]); gl=glide(t*.9) if hc<.98 else {}
        act(fr,cm,1,hx_,gy+S*.004,hh*1.04,lambda c:(shade(c,22,.5,'020820'),wc(c,'he',f=-1,**({**gl} if gl else dict(front=fh,back=(3,-57),lean=4,tilt=5)),wv=1.4*s,tail=(-13,6) if not gl else (-20,0))),rim='ffe0a0' if of>0 else 'cfe4ff',side=-1,k=1)
        if of>0: x,y=cm.pt(hx_-hh*.275,gy-hh*.80); star(fr,x,y-S*.012,S*.022*of,.1,1,g=1.3); glow(fr,x,y,int(S*.30),G,.45*of)
    snow(fr,t,120,'cfe0ff',a=.7); return fr,e
# ---- 16 you kept it too
def s_hands(t):
    fr=base(); e=M.level(t); q=(t-112.1)/9.1; cm=Cam(1.0+.10*ez(q),fx=cx,fy=H*.6); cm.put(fr,Y('p0',lambda:sky([(0,'061034'),(.5,'12306c'),(1,'2c5a96')])),.05); on=L[28][0][1]; wm=ez((t-116)/5); bokeh(fr,t,31,50,.03,.95,('ffd08a','8fb8ff','ffe6b0','6f9ae0'),.34+.34*wm,V(1.9,2.1)); br=S*.006*math.sin(t*1.5)
    y0=H*V(.565,.62); Lm=S*V(.30,.27); jn=ez((t-115.9)/1.9); tch=ez((t-118.3)/1.9)
    hX=W*V(.625,.66)+W*.02*(1-ez((t-112.1)/1)); sX=W*V(.375,.34)-W*V(.52,.75)*(1-jn); z=cm.z
    x1,y1=cm.pt(hX,y0+br); x2,y2=cm.pt(sX,y0+S*.03-br)
    glow(fr,x1-Lm*.1,y1-Lm*.4,int(S*.60),'ffb84a',.34+.1*wm)
    dyn(fr,x1+Lm*1.2,y1,Lm*7,Lm*4,lambda c:(c.translate(-Lm*1.2,0),c.scale(-1,1),c.rotate(-.10),mitten(c,*MITTH,L=Lm*z*1.06)))
    if jn>0: dyn(fr,x2-Lm*1.2,y2,Lm*7,Lm*4,lambda c:(c.translate(Lm*1.2,0),c.rotate(-.10),mitten(c,*MITTS,L=Lm*z)))
    rr=Lm*.50; mid=cx; my=H*V(.40,.555) if not VERT else H*.545; k=M.kick(t); f=lambda a,b:a+(b-a)*tch
    ax,ay=f(x1-Lm*.05,mid+rr*.78),f(y1-Lm*.62,my)+S*.006*math.sin(t*2); bx,by=f(x2+Lm*.05,mid-rr*.78),f(y2-Lm*.62,my)+S*.006*math.sin(t*2+1)
    star(fr,ax,ay,rr*(1+.03*k),.12*math.sin(t*1.3)+.2*tch,.6+.4*math.cos(t*1.3)*(1-tch)+.4*tch*0+.35*tch)
    if jn>0: star(fr,bx,by,rr*(1+.03*k),-.12*math.sin(t*1.3)-.2*tch,.6+.4*math.sin(t*1.2)*(1-tch)+.35*tch)
    if tch>.9: g=ez((t-120.0)/1.0); glow(fr,mid,my,int(S*(.4+.6*g)),'ffe0a0',.55*g); twinkle(fr,mid,my,S*(.10+.22*g),g); [glow(fr,mid+math.cos(a)*S*(.2+.5*g),my+math.sin(a)*S*(.2+.5*g)*.8,int(S*.02),'ffe6a0',.8*g) for a in np.arange(0,6.28,.35)]
    W_=[(L[24][0],'7'),(L[25][0],'6'),(L[25][1],'5'),(L[26][0],'4'),(L[26][1],'3'),(L[27][0],'2'),(L[28][0],'1')]
    for i,(w_,n) in enumerate(W_): nx_=W_[i+1][0][1] if i<6 else 121.6; numb(fr,n,cx,H*V(.145,.27),S*V(.21,.28),t,w_[1],min(nx_+.05,w_[1]+2.0))
    snow(fr,t,120,'dfeaff',big=1.5); motes(fr,t,24,'ffd68a',size=4,a=.4+.5*wm,y0=.1,y1=.9); return fr,e
# ---- 17 happy new year, on the ice
FB=FW(5,120.95,129.0,.24,.08,.92,.08,.42,.20,.36)
def s_boom(t):
    fr=base(); e=M.level(t); q=(t-121.2)/7.4; b=beat(t); cm=Cam(1.12-.09*ez(q)+.012*M.kick(t),fx=cx,fy=H*V(.62,.66)); nightsky(fr,cm,'q',[(0,'141a5a'),(.4,'3a3f9a'),(.65,'8a5aa8'),(.85,'e8848c'),(1,'ffc08a')],200,8,None); fireworks(fr,t,[f if not VERT else (f[0],f[1]*.86+H*.05,f[2]*1.1,*f[3:]) for f in FB]); hz=H*V(.62,.62)
    cm.put(fr,Y('q1',lambda:lay(lambda c:(gables(c,hz+S*.01,131,S*.14,S*.22,S*.10,S*.17,('5a4a9a','6a5098','4a4c9c','7a5896'),'2c2c6e','ffe6e0',WN,lit=.95),c.rectangle(-PX,hz,LW,LH),lin(c,0,hz,0,H+PY,[(0,'ffd8c8',1),(.3,'a894dc',1),(1,'3a4aa0',1)]),c.fill()))),.4)
    k=int(b*2)%2; P=[Y(f'q2{j}',lambda:lay(lambda c:(crowd(c,hz+S*.0,S*.036,140,'3a3a86','ffe0a8',up=.8,arms=(.4,1)[j]),rrect(c,-PX,hz+S*.05,LW,S*.045,S*.01),col(c,'fff4ea'),c.fill()))) for j in (0,1)]; cm.put(fr,P[k],.5)
    def g(c): c.rectangle(-PX,hz+S*.09,LW,LH); lin(c,0,hz+S*.09,0,H+PY,[(0,'e8d0f0',1),(.4,'8a90dc',1),(1,'33459c',1)]); c.fill(); [(c.save(),c.translate(cx,H*V(.86,.835)),c.scale(S*r_,S*r_*.26),c.arc(0,0,1,a,a+2.2),c.restore(),c.set_line_width(3),col(c,'ffffff',.45),c.stroke()) for r_,a in ((.30,.2),(.42,2.5),(.55,4.4),(.36,3.6),(.66,1.2),(.5,.4))]
    cm.put(fr,Y('q3',lambda:lay(g)),.7); streaks(fr,cm,.7,[(W*x,h) for x,h in ((.2,'ff9ab0'),(.4,'ffd890'),(.63,'9fd0ff'),(.82,'ffc890'))],hz+S*.10,S*.34,.14+.12*e)
    a=(t-121.2)*2.3; hh=S*V(.56,.52); gy=H*V(.87,.835); X,Yy=cm.pt(cx,gy); glow(fr,X,Yy-hh*.5,int(S*.55),'ffc870',.26+.2*e); R=17; s1=math.cos(a); z1=math.sin(a)
    def pair(c):
        shade(c,40,.4,'1a1f60'); fly=2.5*math.sin(t*6)
        it=[('she',s1,z1),('he',-s1,-z1)]
        for w_,xx,zz in sorted(it,key=lambda i:i[2]):
            f=-1 if xx>0 else 1; sc=1+.07*zz; c.save(); c.translate(xx*R,zz*3.2); c.scale(sc,sc); m=abs(xx)
            if m>.42: wc(c,w_,f=f,feet=((-3,-6,0),(5,-6,0)),hip=1.5,lean=-7,tilt=-5,front=(R*m*1.0,-72),back=(R*m*1.0+1,-69),tail=(-17,-4),wv=fly,hair=(-12,17),flap=3)
            elif zz>0: bk(c,w_,hands=((-9,-70),(9,-70)),wv=fly,tail=(9,16),hair=(4*xx,20),flap=2*xx)
            else: wc(c,w_,f=f,lean=-2,front=(7,-70),back=(6,-68),wv=fly,tail=(-12,2))
            c.restore()
    act(fr,cm,1,cx,gy,hh,pair,rim='ffe6a8',side=1,k=1,wide=3)
    confetti(fr,t,V(170,120),31,170,24,11); snow(fr,t,60); return fr,e
# ---- 18 the whole town glowed
FC=FW(8,127.4,136.4,.30,.06,.94,.06,.26,.16,.30)
def s_town(t):
    fr=base(); e=M.level(t); q=(t-128.6)/7.9; cm=Cam(1.18-.16*ez(q),dy=-S*.05*(1-ez(q)),fx=cx,fy=H*.7); nightsky(fr,cm,'r',[(0,'121a5c'),(.3,'3440a0'),(.48,'8a62b0'),(.6,'f09a98'),(1,'ffc890')],300,8,None); hz=H*V(.40,.40); fireworks(fr,t,[f if not VERT else (f[0],f[1]*.95+H*.05,f[2],*f[3:]) for f in FC]); sq=(cx,H*V(.755,.74)); 
    def twn(c):
        c.rectangle(-PX,hz,LW,LH); lin(c,0,hz,0,H,[(0,'e0b4d0',1),(.5,'8f98dc',1),(1,'5a6cc0',1)]); c.fill(); r=np.random.default_rng(17)
        for row in range(V(7,10)):
            y=hz+S*(.045+.055*row+.010*row*row)+(S*.17 if row>6 else 0); s=S*(.050+.016*row); x=-PX-r.uniform(0,s)
            while x<W+PX:
                w=s*r.uniform(1,1.35); d=math.hypot((x+w/2-sq[0])/(S*V(.50,.44)),(y-S*.02-sq[1])/(S*.17))
                if d>1.06: gables(c,y,int(r.integers(9999)),w,w*1.01,s*.8,s*1.5,('5a4a9a','6a5098','4a4c9c','7a5896','a0607c'),'2c2c6e','fff0ea',WN,x0=x,x1=x+1,lit=.95,deep=s*.6) if r.random()<.86 else pine(c,x+w/2,y+s*.05,s*1.9,'2a3a7a','3c5496','ffeae0')
                x+=w*1.14
            if row==3: tower(c,cx,y-S*V(.05,.02),S*V(.50,.50),'7a66b4','564a94','30307a','fff0ea')
        ice(c,sq[0],sq[1],S*V(.44,.40),S*.135,'e2cdf2','7484da','fff4ee',8)
    cm.put(fr,Y('r1',lambda:lay(twn)),.6); y3=hz+S*(.045+.165+.09)-S*V(.05,.02); tt=S*.50; hands_(fr,cm,.6,cx,y3-tt*.665,tt*.082,0,lit=.6); x,y=cm.pt(*sq,.6); glow(fr,x,y,int(S*.62),'ffb860',.20+.15*e)
    r=np.random.default_rng(4); w_=ez((t-130.2)/2.2)
    for k in range(80): X,Yy=cm.pt(r.uniform(0,W),hz+S*r.uniform(.03,.60),.6); glow(fr,X,Yy,int(S*.030),'ffc870',(.20+.32*w_)*(.7+.3*math.sin(t*2+k)))
    for k in range(22):   # people around the ice
        a=k/22*6.283+.1; X=sq[0]+S*V(.40,.36)*math.cos(a); Yy=sq[1]+S*.118*math.sin(a)
        if .9<a<2.24: continue
        j=abs(math.sin(math.pi*beat(t)+k*2)); h_=S*.082*(1+.15*math.sin(a)); act(fr,cm,.6,X,Yy-S*.008*j,h_,lambda c:bk(c,('he','she')[k%2],skate=False,hands=((-12,-96+6*j),(12,-96+6*j)),pal=dict(top=('b0506a','4a6ab0','5a8a7a','8a5aa0','d0804a')[k%5],top2=('8a3a56','34508a','3f6a5c','684080','a86038')[k%5],hat=('ffd0a0','c0d8ff','ffb0b8')[k%3],scarf='fff0dc')),rim='ffe6b0',wide=1.6,tall=1.7,k=.6)
    a=(t-128.6)*1.2; hg=ez((t-133)/.9); hh=S*V(.24,.22); s=math.sin(t*1.5)
    def pr(c): shade(c,34,.4,'3a3a80'); d=11-2.2*hg; wc(c,'she',x=-d,f=1,lean=1+2*hg,tilt=-4*hg+s,front=(16,-66),back=(14,-60),wv=s); wc(c,'he',x=d,f=-1,lean=1+2*hg,tilt=5*hg+s,front=(17,-62),back=(14,-57),wv=s)
    act(fr,cm,.6,sq[0],sq[1]+S*.055,hh,pr,rim='fff0b8',side=1,k=1); confetti(fr,t,V(120,95),33,130,18,9); snow(fr,t,70); return fr,e
# ---- 19 two gold stars
def s_pair(t):
    fr=base(); e=M.level(t); q=(t-136.5)/8; cm=Cam(1.02+.09*ez(q),fx=cx,fy=H*V(.55,.6)); nightsky(fr,cm,'s',[(0,'0c1650'),(.4,'2a3f98'),(.7,'7a6cb8'),(.88,'eb9a9c'),(1,'ffd0a0')],700,19,CT,V(.72,.63),ox=q*26); gy=H*V(.90,.86)
    def hs(c): [pine(c,W*X,gy+S*.02,S*h,'2a3a86','3a4f9e','e6ecff') for X,h in ((V(-.01,-.04),.62),(V(.08,.10),.42),(V(.15,.20),.28),(V(.86,.84),.32),(V(.93,.93),.50),(V(1.01,1.05),.64))]; snowbank(c,gy-S*.02,S*.012,51,'f6f4ff','8a98e0')
    cm.put(fr,Y('s1',lambda:lay(hs)),.7); on=ez((t-136.7)/1.2); mv=ez((t-137)/5); sy=H*V(.225,.275); rr=S*V(.075,.080)
    A=[]
    for s in (-1,1):
        x,y=cm.pt(cx+s*S*(V(.30,.27)-.155*mv),sy+S*.012*math.sin(t*1.3+s)-S*.05*math.sin(math.pi*mv),.12); A.append((x,y))
    for s,(x,y) in zip((-1,1),A):
        for j in range(18): glow(fr,x+s*j*S*.020*(1-mv*.6),y+j*S*.012*(1+.0*j),int(S*.035*(1-j/20)),G,.34*(1-j/18)*on)
        star(fr,x,y,rr*on*(1+.05*M.kick(t)),s*.2+.1*math.sin(t+s),.7+.3*math.cos(t*1.2+s),g=1.4); twinkle(fr,x,y,rr*1.5,max(0,math.sin(t*2.2+s))**8)
    hh=S*V(.60,.56); py=H*V(.965,.915); s=math.sin(t*1.2); gl=ez((t-140.9)/.7); d=13.2-1.2*gl
    def pr(c):
        shade(c,40,.35,'3a3a90'); bk(c,'she',x=-d,skate=False,hands=((-12,-50),(d-.8,-50)),tilt=5+5*gl+s,lean=1+2.0*gl,wv=1.5*s,tail=(-6,18)); bk(c,'he',x=d,skate=False,hands=((-d+.8,-50),(13,-50)),tilt=-4-3*gl+s,lean=-1-1.5*gl,wv=1.5*s,tail=(6,20))
    act(fr,cm,1,cx,py,hh,pr,rim='ffe0a0',side=1,k=1,wide=3); x,y=cm.pt(cx,py-hh*.485); glow(fr,x,y,int(S*(.10+.10*gl)),G,.35+.45*gl); cm.put(fr,Y('s2',lambda:lay(lambda c:snowbank(c,H*V(.975,.925),S*.010,57,'ffffff','9aa6e8'))),1.1)
    confetti(fr,t,V(60,46),35,60,14,8); snow(fr,t,150); flakes(fr,t,6,a=.15); return fr,e
# ---- 20 a star drawn on the ice
def topman(c,who,a):
    P=PW[who]; c.save(); c.rotate(a); c.save(); c.scale(.62,1); c.arc(0,0,11,0,7); c.restore(); col(c,P['top']); c.fill(); [(c.arc(4,s*11,3.4,0,7),col(c,P['mitt']),c.fill()) for s in (-1,1)]; c.move_to(-3,2); c.curve_to(-10,4,-14,0,-21,4); c.set_line_width(4); col(c,P['scarf']); c.stroke(); c.arc(1,0,6.6,0,7); col(c,P['hat']); c.fill(); c.arc(0,0,2.8,0,7); col(c,P['scarf'] if who=='she' else P['hat2']); c.fill(); c.restore()
def s_gold(t):
    fr=base(); e=M.level(t); q=(t-144.5)/8; cm=Cam(1.14-.12*ez(q),fx=cx,fy=H*.5,rot=0); X0,Y0,R=cx,H*V(.455,.56),S*V(.30,.36)
    if VERT: Y0=H*.63
    def g(c):
        c.rectangle(-PX,-PY,LW,LH); gg=C.RadialGradient(X0,Y0,0,X0,Y0,max(W,H)*.75); [gg.add_color_stop_rgba(p,*hx(h),1) for p,h in ((0,'4a7ad6'),(.4,'2b52b4'),(1,'101f62'))]; c.set_source(gg); c.fill(); r=np.random.default_rng(6)
        for _ in range(150): a=r.uniform(0,6.28); rr=S*r.uniform(.1,.9); x,y=r.uniform(-PX,W+PX),r.uniform(-PY,H+PY); c.arc(x,y,rr,a,a+r.uniform(.2,.9)); c.set_line_width(r.uniform(1,3)); col(c,'d8ecff',r.uniform(.06,.26)); c.stroke()
        for s in (-1,1):   # snow edges with little lamps
            c.move_to(-PX,Y0+s*S*V(.62,.98)); [c.curve_to(-PX+LW*(k+.3)/7,Y0+s*S*(V(.60,.95)+.03*((-1)**k)),-PX+LW*(k+.7)/7,Y0+s*S*(V(.60,.95)-.03*((-1)**k)),-PX+LW*(k+1)/7,Y0+s*S*V(.61,.96)) for k in range(7)]; c.line_to(W+PX,Y0+s*H*1.5); c.line_to(-PX,Y0+s*H*1.5); c.close_path(); col(c,'eef4ff'); c.fill()
    cm.put(fr,Y('t0',lambda:lay(g)),1); p=spts(X0,Y0,R,0,1,.45); p=p+[p[0]]; k=min(10,max(0,(t-144.3)/6.6*10.0)); pts=[p[0]]
    for i in range(10):
        if k>=i+1: pts.append(p[i+1])
        elif k>i: f=k-i; pts.append((p[i][0]+(p[i+1][0]-p[i][0])*f,p[i][1]+(p[i+1][1]-p[i][1])*f))
    Q=[cm.pt(*a) for a in pts]; o=np.zeros((H//2,W//2,3),np.uint8); cv2.polylines(o,[np.int32([(a*4,b*4) for a,b in Q])],False,bgr('ffa83a'),max(3,int(S*.010)),cv2.LINE_AA,3); full=ez((t-150.9)/.6)
    if full>0: f=np.zeros((H//2,W//2,3),np.uint8); cv2.fillPoly(f,[np.int32([(a*4,b*4) for a,b in Q])],bgr('ffc050'),cv2.LINE_AA,3); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(f,(W,H)),alpha=.32*full),fr)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(cv2.resize(o,(W//4,H//4)),(0,0),7),(W,H)),alpha=.75+.3*e),fr); cv2.add(fr,cv2.resize(cv2.GaussianBlur(o,(0,0),1),(W,H)),fr); cv2.polylines(fr,[np.int32([(a*16,b*16) for a,b in Q])],False,bgr('ffe39a'),max(2,int(S*.0055)),cv2.LINE_AA,4)
    x,y=Q[-1]; i=min(9,int(k)); an=math.atan2(p[i+1][1]-p[i][1],p[i+1][0]-p[i][0]); glow(fr,x,y,int(S*.22),G,.6); u=S*.0040*cm.z
    for s,w_ in ((-1,'she'),(1,'he')):
        xx,yy=x-math.sin(an)*s*u*13,y+math.cos(an)*s*u*13; dyn(fr,xx+u*5,yy+u*8,u*50,u*50,lambda c:(c.scale(u,u),rad(c,0,0,17,'0a1a50',.7))); dyn(fr,xx,yy,u*60,u*60,lambda c:(c.scale(u,u),topman(c,w_,an+.12*math.sin(t*5+s))))
    confetti(fr,t,V(190,140),41,95,30,12,stars=.4); snow(fr,t,60); flakes(fr,t,7,'ffe0a0',a=.2) if False else None; return fr,e
# ---- 21 New Year's morning
def s_home(t):
    fr=base(); e=M.level(t); q=(t-152.5)/16.7; cm=Cam(1.14-.12*ez(q),fx=W*.62,fy=H*.42); cm.put(fr,Y('u0',lambda:sky(DW)),.05); wx,wy,ww,wh=W*V(.055,.06),H*V(.10,.13),S*V(.66,.62),S*V(.60,.70); fl=H*V(.86,.80); x,y=cm.pt(wx+ww*.55,wy+wh*(.72-.20*ez(q)),.1); glow(fr,x,y,int(S*.62),'ffe6a0',.65); cv2.circle(fr,(int(x),int(y)),int(S*.055),bgr('fffbe8'),-1,cv2.LINE_AA)
    cm.put(fr,Y('u1',lambda:cloud(wx+ww*.4,wy+wh*.55,ww*1.1,wh*.32,61,tones=CD)),.12,ox=q*40); cm.put(fr,Y('u2',lambda:lay(lambda c:(gables(c,wy+wh+S*.02,23,S*.15,S*.21,S*.13,S*.22,('b89acc','c8a0c0','a894cc'),'8a78b4','fffaf4',('fff0c0','ffe0a0'),x0=wx-S*.2,x1=wx+ww+S*.2,lit=.35),))),.35); snow(fr,t,60,'ffffff',y1=.8,a=.5)
    ry=H*V(.20,.21); h1,h2=W*V(.615,.56),W*V(.735,.80)
    def rm(c):
        room(c,wx,wy,ww,wh,fl,'e8b8a8','d098a4'); rrect(c,W*V(.53,.40),ry,W*V(.29,.55),S*.028,S*.01); col(c,'a86a62'); c.fill()
        for X in (h1,h2): c.move_to(X,ry+S*.014); c.curve_to(X,ry+S*.05,X+S*.018,ry+S*.055,X+S*.02,ry+S*.034); c.set_line_width(S*.009); col(c,'ffd56a'); c.stroke()
        for X,w_ in ((h1-S*.03,'she'),(h1+S*.06,'she'),(h2-S*.05,'he'),(h2+S*.05,'he')): b=S*.0056; c.save(); c.translate(X,fl+S*.058); c.scale(b*(1.1),b*1.1); P=PW[w_]; boot(c,0,-6,1,dict(boot=P['boot'],boot2=P['boot2']),True); c.restore()
    cm.put(fr,Y('u3',lambda:lay(rm)),1); addpoly(fr,[cm.pt(wx+ww*.1,fl+S*.02),cm.pt(wx+ww*.9,fl+S*.02),cm.pt(wx+ww*1.25,H*1.02),cm.pt(wx+ww*.25,H*1.02)],'fff0c0',.30,12)
    sw=.10*math.sin(t*1.1); u=S*V(.0082,.0068)*cm.z
    for X,w_,o in ((h2,'he',.7),(h1,'she',0)):
        x,y=cm.pt(X,ry+S*.055); s=.10*math.sin(t*1.1+o); dyn(fr,x+u*2,y+u*30,u*60,u*90,lambda c:(c.scale(u,u),c.translate(0,-30),coatshape(c,s,{**PW[w_],'scarf':'cdd8f8' if w_=='he' else 'fff0dc'})))
        if w_=='he': dyn(fr,x+u*2,y+u*20,u*60,u*90,lambda c:(c.scale(u,u),c.translate(0,-20),scarftail(c,-5,-2,-3,34,2*s,'2fc27c','1f9560',6),scarftail(c,5,-2,2,27,2*s,'2fc27c','1f9560',6),c.move_to(-6,-1),c.curve_to(-3,-6,3,-6,6,-1),c.set_line_width(6),col(c,'2fc27c'),c.stroke()))
        else: dyn(fr,x,y+u*2,u*30,u*30,lambda c:(c.scale(u,u),c.translate(0,-6),c.scale(1.05,1.05),c.translate(0,6),beanie(c,PW['she'],True,True)))
    for k,X in enumerate((h1,h2)):   # one star on each pocket
        x,y=cm.pt(X+S*V(.055,.045),ry+S*.055); s=.10*math.sin(t*1.1+(.7 if k else 0)); star(fr,x+u*s*5,y+u*25,S*V(.034,.030),.12+s,.8+.2*math.cos(t+k),g=.55); twinkle(fr,x+u*s*5+S*.01,y+u*24,S*.05,max(0,math.sin(t*1.8+k*1.7))**10)
    motes(fr,t,34,'fff0c0',size=4,a=.8,y0=.05,y1=.9); return fr,e
SC=[(5.0,s_hook),(12.3,s_coat),(18.7,s_fall),(27.2,s_open),(34.9,s_first),(44.4,s_car),(52.2,s_trail),(60.3,s_glow),(68.1,s_hold),(77.5,s_hill),(81.75,s_lace),(89.8,s_round),(94.0,s_scarves),(102.1,s_clock),(112.1,s_ten),(121.2,s_hands),(128.6,s_boom),(136.5,s_town),(144.5,s_pair),(152.5,s_gold),(999,s_home)]
L[0]=[['G',0,0]]; LY=Lyrics(L,skip=(0,),base='fffaf0',hot='ffc84a',y=H*V(.887,.40),size=V(78,100),maxw=V(.80,.86))
_cur=[None]; TT='Confetti in My Coat'; WARM=(s_open,s_first,s_home)
def frame(t):
    i=next(k for k,(b,_) in enumerate(SC) if t<b)
    if _cur[0]!=i: _L.clear(); _cur[0]=i
    fr,e=SC[i][1](t); b=SC[i][0]; X_=.12 if SC[i][1] is s_hands else .28
    if i<len(SC)-1 and SC[i][1] is not s_fall and t>b-X_: n,_=SC[i+1][1](t); k=ez((t-b+X_)/X_); fr=cv2.addWeighted(fr,1-k,n,k,0)
    fr=grade(fr,e*(.15 if SC[i][1] in WARM else .30),bloom=-.12 if SC[i][1] in WARM else .10)
    if SNIP:
        a=ez((125.0-t)/.4); text(fr,"For the one you should",font('story',70),cx,H*.165,'ffffff',a); text(fr,"text at midnight",font('story',70),cx,H*.165+82,'ffd98f',a)
        if t<147.65: LY.draw(fr,t)
        followsign(fr,t,138.95,141.7,cx,H*.255,[[('play','Subscribe on YouTube')],[('cam','@g9.vibe on Instagram')]],820,200,M.kick(t),56)
        cta(fr,t,147.75,TT,'on this channel')
    else:
        a=ez((4.7-t)/.45)
        if t<4.8: x=V(96,cx); y0=H*V(.17,.09); text(fr,'G9 Media presents',font('story',46),x,y0-64,'cfe0ff',a*ez((t+.2)/.3),anchor=V('l','m')); [text(fr,w,font('title',int(sz)),x,y0+dy,h,a,anchor=V('l','m')) for w,sz,dy,h in (('Confetti',V(214,190),0,'ffd98f'),('in My Coat',V(150,140),V(212,190),'fffaf0'))]
        LY.draw(fr,t); followsign(fr,t,74.95,77.7,W*V(.565,.5),H*V(.235,.235),[[(None,'New G9 songs every other day')],[('play','subscribe on YouTube'),('cam','@g9.vibe on Instagram')]],V(1240,980),V(210,180),M.kick(t),V(54,42)); k=ez((t-159.0)/.9)
        if k>0: fr=cv2.convertScaleAbs(fr,alpha=1-.52*k); f=font('title',V(150,98)); text(fr,TT,f,cx,H*.32,'ffd98f',k); text(fr,'Created and produced by G9 Media',font('story',V(62,54)),cx,H*.32+V(200,170),'fffaf0',ez((t-159.7)/.7)); text(fr,'Happy New Year. Subscribe for new songs',font('story',V(46,42)),cx,H*.32+V(292,250),'cfe0ff',ez((t-160.4)/.7))
    logo(fr); f=ez((S1-t)/.9); return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__': main(frame,S0,S1)
