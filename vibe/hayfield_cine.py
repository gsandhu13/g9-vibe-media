from country import *
from lines import load
SNIP=VERT and os.environ.get('SNIP','1')=='1'
S0,S1=(44.0,68.5) if SNIP else (0,179.6)
L=load(); M=Music(); cx=W/2
V=lambda a,b:b if VERT else a
BT=[b['time_s'] for b in json.load(open('beats.json'))['beats']]
def beat(t): return float(np.interp(t,BT,range(len(BT)))) if t<BT[-1] else len(BT)-1+(t-BT[-1])/.6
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
NT=[(0,'041226'),(.3,'0b2f4c'),(.55,'23607a'),(.72,'6f9a92'),(.80,'e8b468'),(1,'ffd48a')]          # June night, afterglow on the horizon
LT=[(0,'030b1e'),(.4,'0a2340'),(.7,'1b4a63'),(.82,'3f7a80'),(1,'7fae9a')]                            # later, deeper night
ST=[(0,'101a2a'),(.4,'24384a'),(.7,'46626e'),(1,'7d9490')]                                            # the storm
SS=[(0,'2f5f8c'),(.3,'7fa6a8'),(.52,'f3c77c'),(.68,'ff9a56'),(.82,'f2693f'),(1,'f2693f')]            # June sunset
DY=[(0,'2f86c8'),(.4,'74bce0'),(.75,'c9ecec'),(1,'fff0c8')]                                           # noon in June
MO=[(0,'6fa3c4'),(.35,'b8d2c8'),(.6,'ffe3a8'),(.8,'ffc27a'),(1,'ffc27a')]                             # morning
CN=('12344e','2c6076','6fa09a','f2c98a'); CL_=('0e2a44','1f4a64','3f7a88','9cc8b8'); CS=('1c2c3c','33495a','5a7480','93a8a8'); CG=('8a5a5a','d8805a','ffb870','ffe9b0'); CW=('8fb4cc','c4dde6','f2f8f4','ffffff')
G='ffd27a'; HAYN=('2c4a44','0c1d28','9a8a4a')
def nsky(fr,cm,p,st=NT,n=420,sd=5,cl=CN,cy=.62,ox=0,milky=False,h=1):
    cm.put(fr,Y(p+'sky',lambda:sky(st)),.04)
    if n: cm.put(fr,Y(p+'st',lambda:stars(n,sd,.6,milky=milky)),.05)
    if cl: cm.put(fr,Y(p+'cl',lambda:over(cloud(W*.10,H*cy,W*.72,H*V(.17,.09)*h,sd+1,tones=cl),cloud(W*.97,H*(cy+.005),W*.66,H*V(.14,.08)*h,sd+4,tones=cl))),.12,ox=ox)
def couple(fr,cm,d,x,y,h,b,pm=HE,pw=SHE,rim='fff0b8',side=-1,turn=True,gap=11,shade=None,sh=.55,sk=30,k=1): act(fr,cm,d,x,y,h,lambda c:(shadowe(c,46,sh,sk=sk),dance(c,b,gap,turn,pm,pw)),rim=rim,side=side,shade=shade,k=k,wide=2.8)
def trk(fr,cm,d,x,y,h,ph=0,flip=False,lamp=1,shade=('0a2030',.30),rim='9fd8d8',**kw):
    act(fr,cm,d,x,y,h,lambda c:(c.scale(-1 if flip else 1,1),shadowe(c,175,.6),truck(c,ph,lamp=mix('5a5a60','fff6cf',lamp),**kw)),rim=rim,side=-1,shade=shade,wide=3.3,tall=1.5,k=.5); s=-1 if flip else 1; X,Yy=cm.pt(x,y,d); u=h/100*(1+(cm.z-1)*d); return X+s*LAMP[0]*u,Yy+LAMP[1]*u,u
def lampson(fr,X,Yy,u,a,s=1,L_=1.05,one=False,e=0):
    if a<=.01: return
    A=.02 if s>0 else math.pi-.02; k=.8+.2*e; beam(fr,X,Yy,A,W*V(L_,1.5),6*u,V(66,60)*u,'ffe29a',.62*a*k); beam(fr,X,Yy,A+.07*s,W*V(.9,1.3),4*u,26*u,'fff2c4',(.30 if one else .46)*a*k); pool(fr,X+s*W*V(.42,.55),Yy+55*u,W*V(.52,.75),52*u,'f2c45a',(.34 if one else .46)*a); lampflare(fr,X,Yy,9*u,a*(.8+.2*e))
# ---- 1 / 20 / 28 / 29 the ballroom from the side
def ball(t,p,t0,dur,st=NT,cl=CN,pm=HE,pw=SHE,one=False,gx=(.17,.13),dz=(1.0,.10),extra=None,turn=True,cxx=(.64,.64),lampa=1,milky=False,far=None,bal=((.93,.50,.050),(.43,.0,.032)),kk=1):
    fr=base(); e=M.level(t); q=(t-t0)/dur; cm=Cam(dz[0]+dz[1]*ez(q),dx=V(26,16)*(q-.5),dy=5*math.sin(t*.4),fx=W*V(.6,.6),fy=H*.74); nsky(fr,cm,p,st,520,7+len(p),cl,V(.66,.655),ox=q*36,milky=milky); hy=H*V(.665,.665); gy=H*V(.795,.80)
    def far_(c): treeline(c,hy+S*.012,S*.060,'17394a',4); treeline(c,hy+S*.02,S*.085,'102c3c',9,x1=W*.33); treeline(c,hy+S*.02,S*.075,'102c3c',12,x0=W*.80)
    cm.put(fr,Y(p+'f',lambda:lay(far_)),.35)
    if far: far(fr,cm,t,hy)
    def g_(c):
        hay(c,hy,'5f7a58','0a1a24',HAYN[2],3,W*.72,1900)
        for x,vx,r in bal: bale(c,W*V(x,min(x,.97)),H*V(.735,.735)+S*vx*.12,S*r*1.35,'b08a44','3a3a34','f0cc80',int(x*100))
    cm.put(fr,Y(p+'g',lambda:lay(g_)),.75); X,Yy,u=trk(fr,cm,.8,W*V(*gx),gy-S*.028,S*V(.285,.235)); la=lampa(t) if callable(lampa) else lampa; lampson(fr,X,Yy,u,la,one=one,e=e)
    if extra: extra(fr,cm,t,gy,-1)
    couple(fr,cm,1,W*V(*cxx),gy+S*V(.012,.02),S*V(.415,.43),beat(t)*kk,pm,pw,turn=turn,shade=('0a2434',.30+.25*(1-la)))
    if extra: extra(fr,cm,t,gy,1)
    cm.put(fr,Y(p+'n',lambda:lay(lambda c:grass(c,H*V(.965,.93),S*.045,V(420,300),6,'12303a','07141c',('d8b45a','f0d890')))),1.4); flies(fr,t,V(30,34),3,.42,.88); return fr,e
def s_hook(t): return ball(t,'a',0,6.7,dz=(1.05,.12))
# ---- 2 the storm takes the power
def s_storm(t):
    fr=base(); e=M.level(t); q=(t-6.7)/4.9; cm=Cam(1.03+.10*ez(q),fx=W*V(.58,.5),fy=H*.62,dx=-14+28*q); nsky(fr,cm,'b',ST,0,21,CS,V(.42,.50),ox=q*60,h=1.7); gy=H*V(.765,.80); hx_,hs=W*V(.58,.5),S*V(.86,.84)
    bl=max(0,math.sin((t-7.5)*3.2))**8*(7.2<t<9.4)   # lightning far away: soft, only in the clouds
    if bl>.02: x,y=cm.pt(W*.20,H*V(.30,.36),.12); glow(fr,x,y,int(S*.42),'cfe6f0',.5*bl); r=np.random.default_rng(3); p=[(x,y-S*.1)]; [p.append((p[-1][0]+r.uniform(-.03,.035)*S,p[-1][1]+S*.032)) for _ in range(12)]; cv2.polylines(fr,[np.int32([(a*16,b*16) for a,b in p])],False,bgr('eaf6ff'),max(2,int(S*.003*bl)+1),cv2.LINE_AA,4)
    cm.put(fr,Y('b1',lambda:lay(lambda c:(treeline(c,H*V(.70,.72),S*.12,'22384a',5),treeline(c,H*V(.72,.735),S*.16,'182c3c',8,x1=W*V(.28,.12))))),.5)
    def g_(c,win): hallfront(c,hx_,gy-S*.02,hs,win=win); 
    def road(c):
        c.rectangle(-PX,gy-S*.02,LW,LH); lin(c,0,gy-S*.02,0,H+PY,[(0,'3c5450',1),(1,'121f28',1)]); c.fill(); poly(c,[(hx_-hs*.12,gy),(hx_+hs*.12,gy),(hx_+hs*.62,H+PY),(hx_-hs*.75,H+PY)],'5a6a68')
        for x,w,y in ((-.12,.16,.06),(.16,.12,.045),(.05,.20,.15)): c.save(); c.translate(hx_+hs*x,gy+S*y); c.scale(1,.18); c.arc(0,0,hs*w,0,7); c.restore(); col(c,'8aa6ac',.55); c.fill()
        for x,h in ((V(.10,.02),.62),(V(.965,.99),.70)): c.rectangle(W*x,gy-S*h,S*.016,S*h); col(c,'101c28'); c.fill(); c.rectangle(W*x-S*.07,gy-S*h*.94,S*.156,S*.012); c.fill()
        c.move_to(W*V(.10,.02),gy-S*.58); c.curve_to(W*.3,gy-S*.50,W*.42,gy-S*.50,hx_,gy-hs*.72); c.curve_to(W*.72,gy-S*.52,W*.84,gy-S*.55,W*V(.965,.99),gy-S*.65); c.set_line_width(3); col(c,'101c28'); c.stroke()
    cm.put(fr,Y('b2',lambda:lay(lambda c:(g_(c,None),road(c)))),1); off=8.55; fl=(1 if t<off-.7 else .55+.45*(math.sin(t*31)>0) if t<off else 0); fl=fl if t<off else max(0,1-(t-off)/.25)*0
    if fl: cm.put(fr,Y('b3',lambda:lay(lambda c:(g_(c,'ffd27a'),road(c)))),1,a=1) if fl>.9 else None
    if fl: 
        for a in (-.36,-.22,0,.22,.36): x,y=cm.pt(hx_+a*hs,gy-hs*.24); glow(fr,x,y,int(hs*.16),'ffb84a',.55*fl)
        x,y=cm.pt(hx_,gy+S*.06); pool(fr,x,y,hs*.5,S*.12,'ffb84a',.4*fl)
    B=swag(hx_-hs*.5,gy-hs*.40,hx_+hs*.5,gy-hs*.40,S*.05,V(12,12)); fl and bulbs(fr,cm,1,B,t,r=.006,a=fl)
    for k,(x,w_) in enumerate(((-.42,0),(-.33,1),(.37,1),(.46,0))):
        P=dict((HE,SHE)[w_],top=('6a5a7a','c0705a','d8a050','4a7a8a')[k]); act(fr,cm,1,hx_+hs*x,gy+S*.035,S*.20,lambda c:(shadowe(c,20,.5),fig(c,('he','she')[w_],0,0,pal=P,hands=((-12,-47),(12,-47)) if k%2 else ((-12,-47),(9,-92)))),rim='ffd890' if fl else '9ab8c8',shade=('10202c',.35 if fl else .55))
    rain(fr,t,V(260,240),'b8d8e8',.55); return fr,e
# ---- 3 the empty stage
def s_stage(t):
    fr=base(); e=M.level(t); q=(t-11.6)/4.7; cm=Cam(1.12-.09*ez(q),fx=W*.5,fy=H*.5,dx=-16+32*q); fl=H*V(.70,.72); sy=fl
    def bg(c):
        c.rectangle(-PX,-PY,LW,LH); lin(c,0,0,0,fl,[(0,'1a1a2a',1),(1,'3a3038',1)]); c.fill(); [(c.rectangle(k*S*.09,-PY,3,LH),col(c,'0c0c18',.6),c.fill()) for k in range(-3,26)]
        wx,wy,ww,wh=W*V(.36,.22),H*V(.10,.20),S*V(.50,.60),S*V(.40,.50); c.rectangle(wx-14,wy-14,ww+28,wh+28); col(c,'5a4a48'); c.fill(); c.rectangle(wx,wy,ww,wh); lin(c,0,wy,0,wy+wh,[(0,'2a4c66',1),(1,'8fb4b8',1)]); c.fill(); c.rectangle(wx+ww/2-5,wy,10,wh); c.rectangle(wx,wy+wh*.5,ww,8); col(c,'5a4a48'); c.fill()
        for s in (-1,1):
            x=W*V(.5,.5)+s*W*V(.40,.47); [(c.move_to(x+s*k*S*.045,-PY),c.curve_to(x+s*(k*S*.045-S*.03),H*.3,x+s*(k*S*.045+S*.02),H*.5,x+s*k*S*.045,sy),c.line_to(x+s*(k+1.1)*S*.045,sy),c.curve_to(x+s*((k+1)*S*.045+S*.02),H*.5,x+s*((k+1)*S*.045-S*.03),H*.3,x+s*(k+1.1)*S*.045,-PY),c.close_path(),col(c,('7a2f38','5c2230')[k%2]),c.fill()) for k in range(9)]
        c.rectangle(-PX,sy,LW,LH); lin(c,0,sy,0,H,[(0,'7a5238',1),(1,'1e1420',1)]); c.fill(); [(c.move_to(cx+k*S*.15,sy),c.line_to(cx+k*S*.34,H+PY),c.set_line_width(3),col(c,'241420',.7),c.stroke()) for k in range(-9,10)]
    cm.put(fr,Y('c0',lambda:lay(bg)),.7); x,y=cm.pt(W*V(.49,.49),H*V(.30,.33),.7); glow(fr,x,y,int(S*.5),'9fd0dc',.22); addpoly(fr,[cm.pt(W*V(.38,.24),sy+4,.7),cm.pt(W*V(.62,.76),sy+4,.7),cm.pt(W*V(.78,1.0),H*1.0,.7),cm.pt(W*V(.30,.06),H*1.0,.7)],'7fb4c0',.22,10)
    def pr(c):
        y0=sy+S*.10; u=S*V(.0042,.0040)
        for X in (W*V(.36,.30),): shx=X; c.save(); c.translate(X,y0); c.scale(u,u); shadowe(c,34,.6); [(c.rectangle(a,-46,3,46),col(c,'8a5a36'),c.fill()) for a in (-16,13)]; rrect(c,-19,-50,38,6,2); col(c,'b47a48'); c.fill(); [(c.rectangle(a,-98,3,50),col(c,'8a5a36'),c.fill()) for a in (-17,14)]; [(rrect(c,-17,b,34,6,2),col(c,'b47a48'),c.fill()) for b in (-96,-80)]; c.translate(2,-64); c.rotate(.22); fiddle(c,.95); c.restore()
        c.save(); c.translate(W*V(.60,.66),y0+S*.01); c.scale(u,u); shadowe(c,34,.6); c.rotate(.10); c.rectangle(-1.5,0,3,6); c.translate(0,-46); c.save(); c.scale(2.05,2.05); fiddle(c,1); c.restore(); c.restore()   # upright bass
        c.save(); c.translate(W*V(.485,.48),y0+S*.02); c.scale(u,u); shadowe(c,14,.6); rrect(c,-10,-3,20,3,1); col(c,'b8b4c0'); c.fill(); c.rectangle(-1,-112,2,110); c.fill(); rrect(c,-5,-126,10,17,4); col(c,'d8d4dc'); c.fill(); [(c.rectangle(-5,-123+k*3.6,10,1.2),col(c,'6a6474'),c.fill()) for k in range(4)]; c.restore()
        c.save(); c.translate(W*V(.735,.86),y0+S*.03); c.scale(u,u); shadowe(c,26,.5); rrect(c,-18,-22,36,22,2); col(c,'6e4a34'); c.fill(); rrect(c,-4,-34,8,12,1); col(c,'fff0d0'); c.fill(); c.restore()
    cm.put(fr,Y('c1',lambda:lay(pr)),1); x,y=cm.pt(W*V(.735,.86),sy+S*.13-S*V(.0042,.0040)*38); f=1+.12*math.sin(t*9)+.06*math.sin(t*23); glow(fr,x,y,int(S*.40*f),'ffa04a',.62); glow(fr,x,y,int(S*.10),'ffd890',.8); dyn(fr,x,y,60,90,lambda c:(c.scale(1,1),c.move_to(0,14),c.curve_to(-11,4,-3,-10,2*math.sin(t*8),-24*f),c.curve_to(4,-8,11,4,0,14),col(c,'fff0b0'),c.fill()),z=S/1080*V(1,1.1)); motes(fr,t,16,'ffd9a0',size=3,a=.5,y0=.2,y1=.9); return fr,e
# ---- 4 everybody goes home
def s_leave(t):
    fr=base(); e=M.level(t); q=(t-16.3)/4.4; cm=Cam(1.02+.12*ez(q),fx=cx,fy=H*.60); fl=H*V(.72,.74); dw,dh=S*V(.62,.66),S*V(.60,.74); dx=cx-dw/2
    cm.put(fr,Y('d0',lambda:sky([(0,'2c5570'),(.45,'6f9aa0'),(.70,'e2c08a'),(1,'ffd89a')])),.05); cm.put(fr,Y('d1',lambda:over(cloud(cx-S*.15,fl-S*.22,S*.9,S*.20,3,tones=CS),)),.15,ox=q*30); cm.put(fr,Y('d2',lambda:lay(lambda c:(treeline(c,fl-S*.02,S*.11,'27485a',4),c.rectangle(-PX,fl-S*.03,LW,LH),lin(c,0,fl-S*.03,0,fl+S*.1,[(0,'5c7a70',1),(1,'2a4248',1)]),c.fill()))),.4)
    for k in range(6):   # neighbours leaving, clean boots
        g=(t-15.6-k*.62)/4.8
        if not 0<g<1: continue
        s_=1-.62*g; X=cx+S*(-.15+.06*((k*37)%7)-.0)*(1+.2*g); Yy=fl+S*.09*(1-g)-S*.012; w_=k%2; P=dict((HE,SHE)[w_],top=('6a5a7a','c0705a','d8a050','4a7a8a','8a5a48','b85a70')[k],top2=('4a3e5a','9a5242','a87838','345a68','64402f','8a4054')[k]); a=math.sin(t*6+k); act(fr,cm,.9,X,Yy,S*V(.40,.42)*s_,lambda c:(shadowe(c,20,.5),fig(c,('he','she')[w_],0,0,pal=P,hip=(0,-47-abs(a)),feet=((-4.2,-1.5-3*max(0,a)),(4.2,-1.5-3*max(0,-a))),hands=((-13,-48+2*a),(13,-48-2*a)))),rim='ffe6b0',shade=('12202c',.50))
    def wl(c):
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-PX,-PY,LW,LH); c.rectangle(dx,fl-dh,dw,dh); lin(c,0,0,0,fl,[(0,'14141f',1),(1,'2c2630',1)]); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING); [(c.rectangle(k*S*.10,-PY,3,fl+PY),col(c,'08080f',.6),c.fill()) for k in range(-3,24) if not dx-20<k*S*.10<dx+dw+20]
        for s in (-1,1): x=cx+s*dw*.5; poly(c,[(x,fl-dh),(x+s*S*.16,fl-dh-S*.05),(x+s*S*.16,fl+S*.06),(x,fl)],'5a4038'); c.move_to(x,fl-dh*.5); c.line_to(x+s*S*.16,fl-dh*.5); c.set_line_width(8); col(c,'3a2828'); c.stroke()
        c.rectangle(dx-14,fl-dh-16,dw+28,16); col(c,'5a4a48'); c.fill(); c.rectangle(-PX,fl,LW,LH); lin(c,0,fl,0,H,[(0,'5a4034',1),(1,'16101a',1)]); c.fill(); [(c.move_to(cx+k*S*.12,fl),c.line_to(cx+k*S*.32,H+PY),c.set_line_width(3),col(c,'1c1018',.7),c.stroke()) for k in range(-9,10)]
        P=swag(-PX,H*.10,W+PX,H*.10,S*.07,30); wire(c,P,'0c0c16',4); [(c.arc(x,y+8,S*.008,0,7),col(c,'6a6470'),c.fill()) for x,y in P[::2]]
    cm.put(fr,Y('d3',lambda:lay(wl)),1); addpoly(fr,[cm.pt(dx,fl),cm.pt(dx+dw,fl),cm.pt(dx+dw*1.5,H*1.05),cm.pt(dx-dw*.5,H*1.05)],'ffd090',.30,12)
    act(fr,cm,1.1,W*V(.735,.80),H*V(.80,.83),S*V(.46,.46),lambda c:(shadowe(c,22,.6),fig(c,'she',0,-1,pal=SHE,lean=1,tilt=3+2*math.sin(t),hands=((-3,-50),(4,-50)),hair=(3,25),skirt=(math.sin(t*1.3),1))),rim='ffdc9a',side=-1,shade=('14202c',.28),k=1); motes(fr,t,14,'ffe0b0',size=3,a=.5); return fr,e
# ---- 5 borrowed green
def s_green(t):
    fr=base(); e=M.level(t); q=(t-20.7)/4; cm=Cam(1.14-.08*ez(q),fx=W*.5,fy=H*.6,dx=12-24*q); nsky(fr,cm,'e',NT,200,5,CN,V(.60,.62),ox=q*30); gy=H*V(.80,.81)
    def bk_(c): treeline(c,gy-S*.10,S*.14,'1a3e4c',3); hay(c,gy-S*.12,'4a6a58','0c1c26','7f8a58',4,W*.2,900)
    cm.put(fr,Y('e1',lambda:lay(bk_)),.6); u=S*V(.0050,.0048)
    def pch(c):
        x0=W*V(.56,.42); c.rectangle(x0,-PY,LW,gy+PY-S*.06); lin(c,x0,0,W,0,[(0,'9a9484',1),(1,'4c525c',1)]); c.fill(); [(c.rectangle(x0,k*S*.045,LW,3),col(c,'3a4450',.6),c.fill()) for k in range(-4,46)]; X=W*V(.74,.70); c.rectangle(X-S*.15,gy-S*.62,S*.36,S*.60); col(c,'e8dcc0'); c.fill(); c.rectangle(X-S*.12,gy-S*.59,S*.30,S*.57); col(c,'182430'); c.fill()
        c.rectangle(x0-S*.05,gy-S*.06,LW,S*.03); col(c,'b8a88c'); c.fill(); c.rectangle(x0-S*.10,gy-S*.03,LW,S*.03); col(c,'8a7f70'); c.fill(); c.rectangle(x0-S*.15,gy,LW,S*.03); col(c,'6a6460'); c.fill(); c.rectangle(x0+S*.015,-PY,S*.035,gy+PY-S*.06); col(c,'e8dcc0'); c.fill()
        lx,ly=x0+S*.03,gy-S*.52; c.move_to(lx,ly-S*.06); c.line_to(lx-S*.07,ly-S*.06); c.set_line_width(5); col(c,'2a2a34'); c.stroke(); lx-=S*.07; c.move_to(lx,ly-S*.06); c.line_to(lx,ly-S*.03); c.stroke(); rrect(c,lx-S*.022,ly-S*.03,S*.044,S*.065,S*.008); col(c,'ffe2a0'); c.fill(); rrect(c,lx-S*.027,ly-S*.04,S*.054,S*.014,4); rrect(c,lx-S*.027,ly+S*.030,S*.054,S*.012,4); col(c,'2a2a34'); c.fill()
    cm.put(fr,Y('e2',lambda:lay(pch)),1); lx,ly=cm.pt(W*V(.56,.42)-S*.04,gy-S*.52); glow(fr,lx,ly,int(S*.50),'ffb04a',.55+.05*math.sin(t*6)); glow(fr,lx,ly,int(S*.10),'fff0c0',.8); pool(fr,lx,gy+S*.02,S*.42,S*.09,'ffb04a',.35)
    s=math.sin(t*1.4); act(fr,cm,1,W*V(.635,.60),gy-S*.058,S*V(.50,.48),lambda c:(shadowe(c,20,.5),fig(c,'she',0,-1,pal=SHE,lean=1,tilt=-2+2*s,hands=((-5,-49),(6,-48)),hair=(4+s,25),skirt=(1.5*s,2))),rim='ffd890',side=-1,k=1,shade=('1a2a34',.10))
    act(fr,cm,1,W*V(.36,.20),gy+S*.02,S*V(.52,.50),lambda c:(shadowe(c,24,.6),fig(c,'he',0,1,pal=HE,lean=2,tilt=4,hands=((11,-58),(9,-60)),elb=(1,1),knee=(-1,-1))),rim='ffd890',side=1,k=1,shade=('0c202c',.25)); flies(fr,t,18,8,.4,.85); return fr,e
# ---- 6 backing through the gate
def s_gate(t):
    fr=base(); e=M.level(t); q=(t-24.7)/9.8; cm=Cam(1.05+.05*ez(q),dx=60-120*ez(q),fy=H*.7); nsky(fr,cm,'g',NT,340,11,CN,V(.63,.64),ox=q*50); hy=H*V(.645,.67); gy=H*V(.775,.81)
    cm.put(fr,Y('g1',lambda:lay(lambda c:(treeline(c,hy+S*.01,S*.075,'17394a',6),hallfront(c,W*V(.90,.86),hy+S*.03,S*.24,wall='6f7a78',wall2='3a4a54',roof='14242f',trim='9aa49a',sign='')))),.35); cm.put(fr,Y('g2',lambda:lay(lambda c:(hay(c,hy,'5f7a58','0a1a24',HAYN[2],5,W*.35,1700),bale(c,W*V(.10,.08),H*.735,S*.06,'b08a44','3a3a34','f0cc80',3)))),.75)
    k=ez((t-27.6)/6.6); x=W*V(1.10,1.45)-W*V(.68,1.0)*k; mv=(x-W)/S; gx_=W*V(.66,.70); h=S*V(.30,.29)
    def gt(c,front):
        if not front: fence(c,gx_+S*.02,W+PX,gy-S*.055,S*.13,'3a4a48',hi='c0a870'); fence(c,-PX,gx_-S*.72,gy-S*.055,S*.13,'3a4a48',hi='c0a870')
        else: rrect(c,gx_+S*.0,gy-S*.03-S*.20,S*.03,S*.235,5); col(c,'22302f'); c.fill()
    cm.put(fr,Y('g3',lambda:lay(lambda c:gt(c,0))),1)
    def gate_(c):   # swung-open gate leaf in perspective
        u=S/1080; P=[(0,0),(-250*u,40*u)]; [c.move_to(0,-150*u+k_*34*u) or c.line_to(-250*u,-150*u+k_*34*u+(34+k_*4)*u) for k_ in range(5)]; c.set_line_width(9*u); col(c,'8a8f7a'); c.stroke(); c.move_to(0,-14*u); c.line_to(-250*u,-116*u); c.set_line_width(7*u); c.stroke(); c.move_to(-250*u,-116*u); c.line_to(-250*u,40*u); c.set_line_width(11*u); c.stroke()
    b=S*.0022*math.sin(t*13)*(0<k<1); X,Yy,u=trk(fr,cm,1,x,gy+b,h,ph=mv*8,lamp=0,people=[(12,HE)] ,shade=('0a2030',.18)); x2,y2=X-LAMP[0]*u*2.1,Yy+4*u; glow(fr,x2,y2,int(30*u),'ff6a4a',.6)
    if 0<k<1: motes(fr,t,16,'d8c890',seed=9,size=7,a=.35,y0=.72,y1=.86)
    cm.put(fr,Y('g4',lambda:lay(lambda c:(gt(c,1),))),1); gX,gY=cm.pt(gx_-S*.62,gy+S*.03); dyn(fr,gX,gY,S*.7,S*.5,gate_)
    a=ez((t-24.6)/.6); w=min(1,max(0,(t-24.7)/3.4)); act(fr,cm,1,W*V(.40,.30)+W*V(.42,.70)*w,gy+S*.035,S*V(.34,.34),lambda c:(shadowe(c,20,.5),fig(c,'he',0,1,pal=HE,lean=9,hip=(0,-47-1.5*abs(math.sin(t*8))),hands=((13*math.sin(t*8),-60),(-13*math.sin(t*8),-60)),elb=(-1,-1),knee=(-1,-1),feet=((-3+15*math.sin(t*8+3.14),-2-8*max(0,math.cos(t*8+3.14))),(-3+15*math.sin(t*8),-2-8*max(0,math.cos(t*8)))))),rim='ffd890',side=1,shade=('0c202c',.3)) if w<1 else None
    s=math.sin(t*1.4); act(fr,cm,1,W*V(.13,.16),gy+S*.03,S*V(.36,.36),lambda c:(shadowe(c,18,.5),fig(c,'she',0,1,pal=SHE,lean=1,tilt=3*s,hands=((6,-50),(8,-50)),elb=(-1,-1),knee=(-1,-1),hair=(-4+s,25),skirt=(-1.5*s,2))),rim='ffe0a0',side=1,shade=('0c202c',.2),k=1)
    cm.put(fr,Y('g5',lambda:lay(lambda c:grass(c,H*V(.965,.93),S*.05,V(420,300),6,'12303a','07141c',('d8b45a','f0d890')))),1.4); flies(fr,t,22,5,.45,.88); return fr,e
# ---- 7 high beams, radio low
def s_beams(t):
    fr=base(); e=M.level(t); q=(t-34.5)/4.6; cm=Cam(1.0+.16*ez(q),fx=cx,fy=H*V(.56,.62)); nsky(fr,cm,'h',LT,500,31,None,ox=q*20,milky=True); gy=H*V(.83,.80); on=ez((t-34.75)/.35)
    cm.put(fr,Y('h1',lambda:lay(lambda c:(treeline(c,H*V(.62,.66),S*.12,'0e2a3a',6),hay(c,H*V(.63,.67),'33504c','0a1720','8a7a44',7,cx,1300)))),.5); h=S*V(.66,.62); act(fr,cm,1,cx,gy,h,lambda c:(shadowe(c,80,.7),truckfront(c,lamps=(on,on),driver=.12+.88*ez((t-36.3)/.7))),rim='7fc0c8',side=-1,shade=('081a28',.42-.2*on),k=.6,wide=1.7,tall=1.5); u=h/100*cm.z; X,Yy=cm.pt(cx,gy)
    for s in (-1,1):
        x,y=X+s*39*u,Yy-51*u; lampflare(fr,x,y,9*u,on*(.85+.25*e),t); beam(fr,x,y,1.57-s*.55,H*V(.62,.40),10*u,60*u,'ffe29a',.40*on)
    for k in range(3):   # soft notes from the radio
        z=(t-36.9-k*.55)/2.2
        if 0<z<1: nx,ny=X+(20+16*k)*u*(1 if k%2 else -1)*(.6+z),Yy-(96+34*z)*u; dyn(fr,nx,ny,90,110,lambda c:(c.save(),c.rotate(-.35),c.scale(1.25,.85),c.arc(-6,26,10,0,7),c.restore(),col(c,'ffe0a0'),c.fill(),c.move_to(9,20),c.line_to(9,-26),c.curve_to(14,-18,26,-14,22,2),c.set_line_width(4),c.stroke()),a=math.sin(math.pi*z)*.9,z=S/1080)
    flies(fr,t,16,6,.35,.85); cm.put(fr,Y('h2',lambda:lay(lambda c:grass(c,H*V(.97,.94),S*.05,V(420,300),9,'1c3a38','07141c',('d8b45a',)))),1.4); return fr,e
# ---- 8 the whole field lights up (from behind the truck)
def s_lit(t):
    fr=base(); e=M.level(t); q=(t-39.1)/4.8; on=ez((t-39.3)/1.0); cm=Cam(1.0+.08*ez(q),dy=-S*.05*(1-ez(q)),fx=cx,fy=H*.6); nsky(fr,cm,'i',NT,620,41,CN,V(.545,.56),ox=q*30,milky=True); hy=H*V(.55,.57)
    def g_(c):
        treeline(c,hy+S*.012,S*.055,'17394a',4); hay(c,hy,'4e6c58','08161f','a89850',8,cx,2300,rows=26,a=.20); r=np.random.default_rng(5)
        for x,y,s_ in ((.20,.06,.030),(.33,.035,.020),(.71,.045,.024),(.84,.09,.040),(.58,.022,.014),(.08,.13,.055),(.94,.16,.065)): bale(c,W*x,hy+S*y*1.25+S*.02,S*s_,'c89a4a','4a4230','ffe09a',int(x*99))
    cm.put(fr,Y('i1',lambda:lay(g_)),.8); X,Yy=cm.pt(W*V(.24,.26),H*V(.86,.80),.9); wx=W*V(.60,.64)
    for s in (-1,1): beam(fr,X+s*S*.10,Yy,math.atan2(hy+S*.10-Yy,wx-X)+s*.09,math.hypot(wx-X,Yy-hy)*1.75,S*.04,S*.30,'ffe08a',.50*on,.75)
    pool(fr,wx,hy+S*.17,W*V(.42,.72)*(.3+.7*on),S*.18,'ffd070',.55*on)
    for k,x in enumerate((.20,.84,.33,.71)): bx,by=cm.pt(W*x,hy+S*(.06,.09,.035,.045)[k],.8); glow(fr,bx-S*.01,by-S*.02,int(S*.05),'ffe0a0',.35*on)
    s=math.sin(t*1.4); act(fr,cm,.9,wx,hy+S*V(.235,.22),S*V(.25,.24),lambda c:(shadowe(c,20,.6),fig(c,'she',0,0,pal=SHE,hands=((-17-6*on,-54-5*on),(17+6*on,-54-5*on)),tilt=4*s,hair=(3*s,25),skirt=(3*s,4))),rim='fff0b8',side=1,shade=('102a34',.30*(1-on)),k=1)
    def tr(c):   # the back of the pickup
        u=S*V(.0062,.0062); c.translate(W*V(.22,.24),H*V(.99,.90)); c.scale(u,u); [(rrect(c,s_*41-11,-16,22,34,5),col(c,'0c0a12'),c.fill()) for s_ in (-1,1)]; c.move_to(-34,-50); c.line_to(-30,-72); c.curve_to(-26,-84,26,-84,30,-72); c.line_to(34,-50); c.close_path(); lin(c,0,-84,0,-50,[(0,'d86a48',1),(1,'6e2229',1)]); c.fill(); rrect(c,-24,-76,48,20,6); col(c,'2a4a50'); c.fill()
        for s_ in (-1,1): c.move_to(s_*40,-8); c.curve_to(s_*42,-44,s_*58,-42,s_*58,-6); c.close_path(); lin(c,0,-44,0,-6,[(0,'c85a40',1),(1,'5a1c26',1)]); c.fill()
        rrect(c,-44,-50,88,42,3); lin(c,0,-50,0,-8,[(0,'c04a34',1),(1,'5a1c26',1)]); c.fill(); rrect(c,-46,-53,92,6,3); col(c,'f08a62'); c.fill(); rrect(c,-36,-42,72,26,3); c.set_line_width(1.4); col(c,'5a1c26'); c.stroke(); rrect(c,-60,-10,120,8,3); col(c,'b8b0b4'); c.fill(); [(c.arc(s_*50,-20,4.2,0,7),col(c,'ff5a40'),c.fill()) for s_ in (-1,1)]
    cm.put(fr,Y('i2',lambda:lay(tr)),1.25)
    for s_ in (-1,1): x,y=cm.pt(W*V(.22,.24)+s_*50*S*.0062,H*V(.99,.90)-20*S*.0062,1.25); glow(fr,x,y,int(S*.10),'ff5a40',.55)
    flies(fr,t,34,9,.42,.80); return fr,e
# ---- 9 headlights for a chandelier
def s_front(t):
    fr=base(); e=M.level(t); q=(t-43.9)/5.1; cm=Cam(1.03+.13*ez(q),fx=cx,fy=H*V(.60,.66),dx=10*math.sin(t*.5)); nsky(fr,cm,'j',NT,460,51,CN,V(.58,.60),ox=q*30); hy=H*V(.64,.66); gy=H*V(.80,.81)
    cm.put(fr,Y('j1',lambda:lay(lambda c:(treeline(c,hy,S*.11,'14323f',6),hay(c,hy,'7c8a58','0a1a22','c8a858',7,cx,1700),bale(c,W*V(.10,.0),hy+S*.07,S*.075,'b08a44','3a3a34','f0cc80',3),bale(c,W*V(.87,.95),hy+S*.05,S*.06,'b08a44','3a3a34','f0cc80',5)))),.6); h=S*V(.52,.50); ty=gy-S*.075; act(fr,cm,.8,cx,ty,h,lambda c:(shadowe(c,80,.6),truckfront(c)),rim='8fd0d0',side=-1,shade=('0a2030',.50),k=.4,wide=1.7,tall=1.5); u=h/100*(1+(cm.z-1)*.8); X,Yy=cm.pt(cx,ty,.8); pool(fr,X,gy,W*V(.42,.7),S*.20,'f2c45a',.52)
    for s in (-1,1): lampflare(fr,X+s*39*u,Yy-51*u,11*u,.95+.25*e+.15*M.kick(t),t); beam(fr,X+s*39*u,Yy-51*u,1.57-s*.75,S*.85,8*u,60*u,'ffe29a',.30)
    couple(fr,cm,1,cx,gy+S*.02,S*V(.47,.50),beat(t),rim='ffe8a8',side=-1,shade=('0a1e2a',.34),sk=0,turn=False); flies(fr,t,30,12,.35,.85); motes(fr,t,18,'ffe0a0',size=4,a=.6,y0=.4,y1=.85); cm.put(fr,Y('j2',lambda:lay(lambda c:grass(c,H*V(.965,.93),S*.05,V(420,300),9,'1c3a38','07141c',('d8b45a','f0d890')))),1.4); return fr,e
# ---- 10 fireflies buying tickets, a cricket listening
def bugticket(c,t,k):
    """firefly with a paper ticket, looking right; about 60 wide"""
    w=.5+.5*math.sin(t*26+k); [(c.save(),c.translate(-2,-8),c.rotate(-1.1+a*.5-.3*w),c.scale(1,.42),c.arc(17,0,17,0,7),c.restore(),col(c,'dff4f0',.45),c.fill()) for a in (0,1)]
    c.save(); c.scale(1,.72); c.arc(-15,3,12,0,7); c.restore(); col(c,'f4ff8a'); c.fill(); smooth(c,[(-12,-8),(4,-9),(11,-3),(10,5),(-3,8),(-13,7)]); col(c,'5a3a34'); c.fill(); c.arc(14,-3,7.5,0,7); col(c,'c0503c'); c.fill(); c.arc(17,-4.5,2.3,0,7); col(c,'14101c'); c.fill(); c.arc(17.8,-5.3,.8,0,7); col(c,'ffffff'); c.fill()
    for a in (-1,1): c.move_to(17,-9); c.curve_to(20,-17,25+a*3,-19,28+a*4,-17+a*2); c.set_line_width(1.2); col(c,'5a3a34'); c.stroke()
    c.move_to(6,5); c.line_to(15,13); c.set_line_width(1.8); col(c,'5a3a34'); c.stroke(); c.save(); c.translate(24,15); c.rotate(.12*math.sin(t*3+k)); rrect(c,-12,-7,25,14,2.5); col(c,'ffe9b8'); c.fill(); c.move_to(5,-7); c.line_to(5,7); c.set_line_width(1); c.set_dash([2,2]); col(c,'c0503c'); c.stroke(); c.set_dash([]); gstar(c,-3.5,0,4.4); c.restore()
def cricket(c,t):
    """cricket on a stem, looking left, legs fiddling"""
    s=math.sin(t*9)*3; tap(c,(26,-14),(44,-44+s),5,2.6,'2c5a34'); tap(c,(44,-44+s),(60,2),2.4,1.6,'2c5a34'); smooth(c,[(-20,-14),(-4,-22),(24,-20),(48,-10),(46,-2),(14,2),(-14,0)]); col(c,'3f7a42'); c.fill(); smooth(c,[(-6,-21),(20,-21),(50,-9),(20,-10),(-4,-14)]); col(c,'74a858'); c.fill(); c.arc(-25,-11,13,0,7); col(c,'4f8a4a'); c.fill(); c.arc(-30,-14,4.2,0,7); col(c,'14101c'); c.fill(); c.arc(-31.4,-15.4,1.4,0,7); col(c,'ffffff'); c.fill(); c.move_to(-35,-5); c.curve_to(-32,-2,-28,-2,-25,-4); c.set_line_width(1.6); col(c,'1c3a24'); c.stroke()
    for a in (0,1): c.move_to(-28,-22); c.curve_to(-38,-50-a*8,-56+a*20,-64+s*.6,-76+a*30,-62-a*10+s); c.set_line_width(1.5); col(c,'3f7a42'); c.stroke()
    for x in (-12,2,16): c.move_to(x,0); c.line_to(x-6,9); c.line_to(x-3,16); c.set_line_width(2.6); col(c,'2c5a34'); c.stroke()
def s_tickets(t):
    fr=base(); e=M.level(t); q=(t-49)/4.9; cm=Cam(1.02+.07*ez(q),dx=-20+40*q,fx=cx,fy=H*.6); nsky(fr,cm,'k',NT,260,61,None,ox=0); hy=H*V(.60,.62)
    def far_(c): treeline(c,hy,S*.10,'1c4452',6); hay(c,hy,'8a9a5c','0c1e26','d8b45a',7,W*.3,700)
    cm.put(fr,Y('k1',lambda:soft(lay(far_),12)),.4); x0,y0=W*V(.27,.30),hy+S*.075; X,Yy=cm.pt(x0-S*.17,y0-S*.06,.4)
    for s in (-1,1): glow(fr,X+s*S*.022,Yy,int(S*.20),'ffd070',.6); glow(fr,X+s*S*.022,Yy,int(S*.045),'fff6d8',.9)
    couple(fr,cm,.4,x0,y0,S*.155,beat(t),rim='fff0b8',shade=('0e2832',.45),sk=20); fr[:]=cv2.addWeighted(fr,.35,cv2.GaussianBlur(fr,(0,0),7),.65,0)
    px_,py_=W*V(.745,.76),H*V(.955,.90)
    def nr(c):
        r=np.random.default_rng(4); w=S*.085; c.rectangle(px_-w/2,py_-S*V(.60,.66),w,S*.95); lin(c,px_-w/2,0,px_+w/2,0,[(0,'a8845a',1),(.4,'6a5040',1),(1,'2a2a30',1)]); c.fill(); poly(c,[(px_-w/2,py_-S*V(.60,.66)),(px_+w/2,py_-S*V(.60,.66)),(px_+w*.38,py_-S*V(.625,.685)),(px_-w*.35,py_-S*V(.62,.68))],'c8a070'); [(c.move_to(px_+w*a,py_-S*.55),c.curve_to(px_+w*a+3,py_-S*.3,px_+w*a-4,py_-S*.2,px_+w*a,py_),c.set_line_width(2),col(c,'1c1a20',.5),c.stroke()) for a in (-.25,.05,.3)]
        sx,sy,sw,sh=px_,py_-S*V(.505,.565),S*.33,S*.125; c.save(); c.translate(sx,sy); c.rotate(-.05); rrect(c,-sw/2,-sh/2,sw,sh,8); lin(c,0,-sh/2,0,sh/2,[(0,'ffe2a0',1),(1,'c98f4a',1)]); c.fill(); rrect(c,-sw/2+7,-sh/2+7,sw-14,sh-14,6); c.set_line_width(3); col(c,'7a3026'); c.stroke(); words(c,'TICKETS',0,S*.004,S*.050,'7a3026'); words(c,'one dance each',0,S*.040,S*.024,'7a3026'); [(c.arc(a*sw*.45,-sh*.36,4,0,7),col(c,'3a2a28'),c.fill()) for a in (-1,1)]; c.restore()
        grass(c,H*V(.93,.88),S*.15,V(330,260),5,'2f6a48','0c2a28',('ffe9a0','f0a0a0'))
        c.move_to(W*V(.545,.40),H+PY); c.curve_to(W*V(.545,.40),H*V(.85,.84),W*V(.53,.37),H*V(.78,.775),W*V(.505,.33),H*V(.735,.745)); c.curve_to(W*V(.49,.30),H*V(.72,.735),W*V(.46,.24),H*V(.72,.735),W*V(.44,.20),H*V(.735,.745)); c.set_line_width(S*.011); col(c,'4f8a50'); c.stroke()
    cm.put(fr,Y('k2',lambda:lay(nr)),1); x,y=cm.pt(W*V(.488,.285),H*V(.722,.736)); u=S*.0019*cm.z; dyn(fr,x,y-u*14,u*190,u*190,lambda c:(c.scale(u,u),cricket(c,t)))
    for k in range(6):   # the queue in the air
        g=((t-48.6)*.16+k/6)%1.0; X=W*V(.02+.62*g,-.15+.90*g); Yy=H*V(.40+.055*math.sin(g*7+k)-.06*g,.515-.012*math.sin(g*7+k)-.012*g)+S*.012*math.sin(t*2.4+k*2); a=ez(g/.08)*ez((1-g)/.10); z=S*V(.00185,.0021); b=.7+.3*math.sin(t*3+k); glow(fr,X-15*z,Yy+3*z,int(66*z),'e6ff7a',.75*b*a); dyn(fr,X,Yy,110*z,90*z,lambda c:(c.scale(z,z),bugticket(c,t,k)),a=a)
    x,y=cm.pt(px_,py_-S*.5); glow(fr,x,y,int(S*.26),'e6d080',.16); flies(fr,t,14,14,.3,.8,size=.8); return fr,e
# ---- 11 no roof, no rules
def s_noroof(t):
    fr=base(); e=M.level(t); q=(t-53.9)/5.1; cm=Cam(1.0+.09*ez(q),dy=-S*.05*ez(q),fx=cx,fy=H*.9); cm.put(fr,Y('l0',lambda:sky(LT)),.04); a=spin(Y('l1',lambda:stars(900,71,1.0)),q*9,cx,H*V(.95,.85)); b=spin(Y('l1',lambda:0),q*9-1.1,cx,H*V(.95,.85)); cm.put(fr,np.maximum(a,cv2.convertScaleAbs(b,alpha=.6)),.05)
    for t1,x,y in ((54.7,.22,.14),(56.6,.86,.22),(57.9,.40,.10)):
        g=(t-t1)/.8
        if 0<g<1:
            for j in range(14): glow(fr,W*x+S*.55*(g-j*.018)*(1 if x<.5 else -1),H*y+S*.24*(g-j*.018),int(S*.016*(1-j/16)),'e8fff4',.7*(1-j/14)*math.sin(math.pi*g))
    gy=H*V(.80,.81); f=lambda x:gy+S*.10*((x-cx)/(W*.55))**2
    def hl(c): c.move_to(-PX,H+PY); [c.line_to(x,f(x)) for x in range(-PX,W+PX+20,14)]; c.line_to(W+PX,H+PY); lin(c,0,gy,0,H,[(0,'5a6a40',1),(.35,'1c3a34',1),(1,'07141c',1)]); c.fill(); r=np.random.default_rng(3); [(lambda x,l:(c.move_to(x,f(x)+4),c.line_to(x+r.uniform(-.4,.4)*l,f(x)-l),c.set_line_width(2.4),col(c,('8a9a50','3a5a40')[r.integers(2)]),c.stroke()))(r.uniform(-PX,W+PX),S*r.uniform(.006,.022)) for _ in range(700)]
    x,y=cm.pt(cx,gy+S*.05); glow(fr,x,y,int(S*.62),'ffc860',.42+.2*e); cm.put(fr,Y('l2',lambda:lay(hl)),1); pool(fr,x,y,S*.6,S*.10,'ffd070',.5)
    bt=beat(t); act(fr,cm,1,cx,gy+S*.006,S*V(.44,.50),lambda c:(shadowe(c,44,.5),dance(c,bt-beat(56.2)+8 if t>=56.2 else bt,11,t>=56.2,HE,SHE)),rim='ffe8a8',side=1,shade=('0a1e2a',.25),k=1,wide=2.8)
    cm.put(fr,Y('l3',lambda:lay(lambda c:[(lambda x,l,b:(c.move_to(x-S*.012,H+PY),c.curve_to(x-S*.004,H-l*.5,x+b*.4,H-l*.8,x+b,H-l),c.curve_to(x+b*.5,H-l*.7,x+S*.012,H-l*.4,x+S*.014,H+PY),c.close_path(),col(c,'050f16'),c.fill()))(W*X,S*l,S*b) for X,l,b in ((-.02,.62,.10),(.03,.46,.12),(.08,.30,.05),(.93,.34,-.06),(.98,.52,-.10),(1.03,.66,-.12),(.135,.2,.04),(.88,.2,-.03))])),1.6); flies(fr,t,26,16,.35,.92); return fr,e
# ---- 12 from straight above
def s_top(t,pm=HE,pw=SHE,t0=59.0,dur=3.3,p='m',one=False):
    fr=base(); e=M.level(t); q=(t-t0)/dur; cm=Cam(1.14-.13*ez(q),fx=cx,fy=H*.5); X0,Y0=W*V(.60,.54),H*V(.45,.635)
    def g_(c):
        c.rectangle(-PX,-PY,LW,LH); col(c,'16343a'); c.fill(); r=np.random.default_rng(6)
        for k in range(-8,40): c.save(); c.rotate(.12); c.rectangle(-LW,k*S*.075,3*LW,S*.036); col(c,'5a6a44',.55); c.fill(); c.restore()
        for _ in range(5200): x,y,l=r.uniform(-PX,W+PX),r.uniform(-PY,H+PY),S*r.uniform(.008,.020); a=.12+r.normal(0,.5); c.move_to(x,y); c.line_to(x+math.cos(a)*l,y+math.sin(a)*l); c.set_line_width(r.uniform(1.4,3)); col(c,('8a9050','c0a858','2c4a40','0e2630')[r.integers(4)],.7); c.stroke()
        for x,y in ((V(.93,.92),V(.46,.36)),(V(.86,.10),V(.90,.86))): rrect(c,W*x-S*.07,H*y-S*.06,S*.14,S*.12,S*.02); lin(c,W*x-S*.07,0,W*x+S*.07,0,[(0,'e2b860',1),(1,'6a5a3a',1)]); c.fill()
    cm.put(fr,Y(p+'1',lambda:lay(g_)),1); x,y=cm.pt(-S*.02,Y0)
    fr[:]=cv2.convertScaleAbs(fr,alpha=.55)
    for s in ((-1,) if one else (-1,1)): beam(fr,x,y+s*S*.085,s*-.02,W*V(1.05,1.4),S*.05,S*.40,'ffdf8c',.62*(.85+.2*e),.9)
    X,Yy=cm.pt(X0,Y0); u=S*V(.0074,.0076)*cm.z; b=beat(t)
    addpoly(fr,[(0,0)]*3,'000000',0); sh=np.zeros((H//4,W//4),np.uint8); cv2.fillPoly(sh,[np.int32([((X)/4,(Yy-15*u)/4),((X)/4,(Yy+15*u)/4),((X+W*.62)/4,(Yy+46*u)/4),((X+W*.62)/4,(Yy-46*u)/4)])],150); g=np.linspace(1,0,W//4)[None]; k=np.clip((np.arange(W//4)-X/4)/(W*.62/4),0,1); sh=cv2.resize(cv2.GaussianBlur((sh*(1-k)[None]).astype(np.uint8),(0,0),5),(W,H)); fr[:]=cv2.multiply(fr,cv2.merge([255-sh]*3),scale=1/255)
    dyn(fr,X,Yy,u*90,u*90,lambda c:(c.scale(u,u),topdance(c,b*1.0,pm,pw))); glow(fr,X-u*22,Yy,int(u*34),'fff0b8',.30); flies(fr,t,22,18,.05,.95,size=1.2); return fr,e
# ---- 13 / 30 the light in the valley
def s_valley(t,p='n',t0=62.3,dur=6.2,many=False,st=LT):
    fr=base(); e=M.level(t); q=(t-t0)/dur; cm=Cam(1.30-.26*ez(q),fx=cx,fy=H*V(.62,.66),dx=16*(q-.5)); nsky(fr,cm,p,NT,720,81 if not many else 83,CN,V(.43,.485),ox=q*30,milky=True); hy=H*V(.44,.50); X0,Y0=W*V(.5,.5),H*V(.655,.665)
    def g_(c):
        ridge(c,hy-S*.02,S*.022,'1c4456',5,h2='143444'); treeline(c,hy+S*.02,S*.022,'12303e',7); c.rectangle(-PX,hy+S*.01,LW,LH); lin(c,0,hy,0,H,[(0,'2c5a5a',1),(1,'081820',1)]); c.fill(); r=np.random.default_rng(12); vy=hy-S*.35; pr=lambda x,y:(cx+(x-cx)*(y-vy)/(H*.75-vy),y)
        ys=[hy+S*.01+S*(.62)*(k/7)**1.7 for k in range(9)]
        for a,b in zip(ys,ys[1:]):
            x=-LW*1.2
            while x<LW*1.6: w=LW*r.uniform(.16,.34); poly(c,[pr(x,a),pr(x+w,a),pr(x+w,b),pr(x,b)],('2f6258','3a6a50','24504e','4a6a48','1f4448')[r.integers(5)],.75); [ (c.move_to(*pr(x+w*z/6,a)),c.line_to(*pr(x+w*z/6,b)),c.set_line_width(1.6),col(c,'7a8a58',.25),c.stroke()) for z in range(1,6)] if r.random()<.55 else None; x+=w
            c.move_to(-PX,b); c.line_to(W+PX,b); c.set_line_width(2+4*(b-hy)/S); col(c,'10282f',.8); c.stroke()
            for _ in range(int(60)): x=r.uniform(-PX,W+PX); z=S*(.006+.022*(b-hy)/S/.62)*r.uniform(.7,1.3); c.arc(x,b-z*.6,z,0,7); col(c,'0f2a32'); c.fill()
        c.move_to(W*.98,hy+S*.02); c.curve_to(W*.75,hy+S*.10,W*.80,hy+S*.20,X0+S*.30,Y0+S*.06); c.set_line_width(S*.010); col(c,'8a9a7a',.55); c.stroke()
        for x,y in ((.14,.09),(.30,.045),(.72,.05),(.88,.13),(.06,.24)): X,Yy=W*x,hy+S*y; z=S*(.012+.05*y); poly(c,[(X-z,Yy),(X-z,Yy-z),(X,Yy-z*1.8),(X+z,Yy-z),(X+z,Yy)],'20404a'); c.rectangle(X-z*.3,Yy-z*.8,z*.6,z*.5); col(c,'ffd27a'); c.fill()
    cm.put(fr,Y(p+'1',lambda:lay(g_)),.7)
    for x,y in ((.14,.09),(.30,.045),(.72,.05),(.88,.13),(.06,.24)): X,Yy=cm.pt(W*x,hy+S*y,.7); glow(fr,X,Yy-S*.01,int(S*.03),'ffc860',.5)
    X,Yy=cm.pt(X0,Y0,.7); z=1+(cm.z-1)*.7
    if not many: x,y=X-S*.16*z,Yy-S*.012*z; beam(fr,x,y,.03,S*.62*z,S*.010,S*.10,'ffe29a',.85,1.1); pool(fr,X+S*.03,Yy+S*.02,S*.36*z,S*.085*z,'ffd070',.85+.1*e); glow(fr,x,y,int(S*.09),'fff2c4',.9); h=S*.052; trk(fr,cm,.7,X0-S*.225,Y0+S*.010,h); couple(fr,cm,.7,X0+S*.02,Y0+S*.018,S*.078,beat(t),sk=24)
    else:
        n=11; R=S*V(.40,.36)
        for k in range(n):
            a=k/n*6.283+.3; on=ez((t-t0-.35*((k*4)%n)*.9)/.7); x0,y0=X0+R*math.cos(a),Y0+S*.02+R*.34*math.sin(a); X1,Y1=cm.pt(x0,y0,.7); dx,dy=X-X1,Yy+S*.02-Y1; f=1 if dx>0 else -1; zz=.75+.35*(math.sin(a)+1)/2
            pal=[('b8402f','6e2229','f08a62'),('4a8fa8','23506a','a8dce0'),('d8a84a','7a5424','ffe09a'),('6a9a5a','34583a','b8dc98'),('d8d0c0','7a7a80','ffffff')][k%5]
            trk(fr,cm,.7,x0-f*S*.05,y0,S*.056*zz,flip=f<0,lamp=on,red=pal[0],dk=pal[1],hi=pal[2]); beam(fr,X1+f*S*.02*z,Y1-S*.028*zz,math.atan2(dy,dx),math.hypot(dx,dy)*1.05,S*.006,S*.065,'ffe29a',.55*on,.9); glow(fr,X1+f*S*.02*z,Y1-S*.028*zz,int(S*.07),'fff2c4',.85*on)
        pool(fr,X,Yy+S*.02,S*.44*z,S*.14*z,'ffd070',.75*ez((t-t0)/3)+.1*e)
        C_=[(0,0,HE3,SHE3),(-.17,.035,GROOM,BRIDE),(.17,.03,dict(HE,top='c0705a'),dict(SHE,top='d8a050',top2='a87838')),(-.06,-.045,dict(HE,top='8a5a8a'),dict(SHE,top='6a8ac0',top2='48649a')),(.09,-.04,dict(HE,top='5a8a5a'),dict(SHE,top='d06a7a',top2='a04a5c')),(.02,.085,dict(HE,top='d8b080'),dict(SHE,top='8ac0c8',top2='5a909a'))]
        for k,(x,y,a,b) in enumerate(sorted(C_,key=lambda z_:z_[1])): couple(fr,cm,.7,X0+S*x*1.25,Y0+S*(.03+y),S*(.088+.12*y),beat(t)+k*3,a,b,sk=0,rim='fff0b8')
    flies(fr,t,24,21,.45,.9,size=.7); return fr,e
# ---- 14 the coffee can
def s_can(t):
    fr=base(); e=M.level(t); q=(t-68.5)/4.7; cm=Cam(1.02+.09*ez(q),dx=-18+36*q,fx=W*.55,fy=H*.6); cm.put(fr,Y('o0',lambda:sky(MO)),.04); sx,sy=cm.pt(W*V(.30,.24),H*V(.40,.44),.08); glow(fr,sx,sy,int(S*.50),'fff0b8',.34); cv2.circle(fr,(int(sx),int(sy)),int(S*.045),bgr('fffbe8'),-1,cv2.LINE_AA); cm.put(fr,Y('o1',lambda:cloud(W*.8,H*V(.42,.48),W*.8,H*V(.16,.10),5,tones=CG)),.12,ox=q*40); hy=H*V(.62,.62); hx_=W*V(.60,.62); hs=S*V(.42,.44); gy=hy+S*.10
    def g_(c):
        treeline(c,hy,S*.10,'8a9a6a',4,'ffe0a0'); hay(c,hy,'c0b468','6a8a48','f0d88a',5,W*.4,1500); poly(c,[(hx_-S*.02,gy),(hx_+S*.03,gy),(hx_+S*.10,H+PY),(hx_-S*.24,H+PY)],'e8d0a0'); house(c,hx_,gy-S*.012,hs,'fff2dc','c8a890','b85a48','8fc0c8'); tree(c,hx_+hs*.86,gy+S*.02,S*.42,'6a4a38','7aa052',4,'ffe9a0')
        c.save(); c.translate(hx_-hs*.95,gy+S*.03); c.scale(S/1080*1.2,S/1080*1.2); c.rectangle(-5,-110,10,112); c.rectangle(-5,-110,92,9); col(c,'fff6e6'); c.fill(); rrect(c,14,-92,72,46,4); col(c,'c0503c'); c.fill(); words(c,'SOLD',50,-61,24,'fff6e0'); c.restore()
    cm.put(fr,Y('o2',lambda:lay(g_)),.6); ph=(t-68.5)*1.7; X,Yy=hx_-S*V(.10,.12)+S*.06*q,gy+S*(.20-.10*q); act(fr,cm,.6,X,Yy,S*(.26-.05*q),lambda c:(shadowe(c,34,.35,'3a3a20'),walkers(c,ph,pm=HE,pw=dict(SHE))),rim='fff2c0',side=-1,k=1)
    def nr(c):
        y=H*V(.80,.80); c.rectangle(-PX,y,LW,S*.055); lin(c,0,y,0,y+S*.055,[(0,'c08a5c',1),(1,'6a4434',1)]); c.fill(); c.rectangle(-PX,y+S*.055,LW,LH); col(c,'6a5a50',.0); c.fill(); [(c.rectangle(k*S*.13,y+S*.055,S*.045,LH),lin(c,k*S*.13,0,k*S*.13+S*.045,0,[(0,'a87450',1),(1,'5a3a30',1)]),c.fill()) for k in range(-3,20)]
        c.save(); c.translate(W*V(.20,.25),y+S*.006); u=S*V(.0030,.0029); c.scale(u,u); c.save(); c.translate(30,0); c.scale(1,.1); rad(c,0,0,70,'4a3020',.5); c.restore()
        for a,h,k in ((-14,-116,'8ab88a'),(2,-122,'a8cca0'),(15,-114,'7aa87a')): c.save(); c.translate(a,-86); c.rotate((a)/90); rrect(c,-9,h+86,18,50,3); col(c,k); c.fill(); rrect(c,-6,h+91,12,40,2); c.set_line_width(1.2); col(c,'4a7a58'); c.stroke(); c.arc(0,h+108,4,0,7); c.stroke(); c.restore()
        rrect(c,-31,-86,62,86,6); lin(c,-31,0,31,0,[(0,'7a2a24',1),(.3,'e0604a',1),(.55,'c84a38',1),(1,'6a2220',1)]); c.fill(); [(rrect(c,-32,b,64,5,2.5),lin(c,-32,0,32,0,[(0,'8a8088',1),(.35,'ffffff',1),(1,'7a707a',1)]),c.fill()) for b in (-88,-4)]; rrect(c,-24,-68,48,40,5); col(c,'fff0d0'); c.fill(); words(c,'OUR',0,-51,12,'7a3026'); words(c,'HOUSE',0,-36,11,'7a3026')
        for a,b in ((46,0),(60,0),(52,-4),(74,0)): c.save(); c.translate(a,b-2.4); c.scale(1,.34); c.arc(0,0,8,0,7); col(c,'d89a3a'); c.fill(); c.arc(0,-3,8,0,7); col(c,'ffd87a'); c.fill(); c.restore()
        c.restore()
    cm.put(fr,Y('o3',lambda:lay(nr)),1.2); motes(fr,t,18,'fff0c0',size=4,a=.7,y0=.2,y1=.8); return fr,e
# ---- 15 two kids and a one-eyed hound
def kid(c,who,x,ph,pal,s=.62):
    a=math.sin(ph); q=math.sin(ph+math.pi); c.save(); c.translate(x,0); c.scale(s,s); w=dict(HE,**pal) if who=='he' else dict(SHE,**pal); w.pop('cow',None) if who=='he' else None
    fig(c,who,0,1,pal=w,lean=8,hip=(0,-45-2*abs(a)),hands=((13*a,-64),(-13*a,-64)) if who=='he' else ((10,-92+5*a),(-10,-90-5*a)),elb=(-1,-1),knee=(-1,-1),feet=((-2+15*q,-2-9*max(0,math.cos(ph+math.pi))),(-2+15*a,-2-9*max(0,math.cos(ph)))),hair=(-14,18+3*a),skirt=(-2-2*a,2)); c.restore()
def s_kids(t):
    fr=base(); e=M.level(t); q=(t-73.2)/4; cm=Cam(1.05,dx=-40+80*q,fy=H*.7); cm.put(fr,Y('p0',lambda:sky(SS)),.04); sx,sy=cm.pt(W*V(.66,.62),H*V(.50,.54),.06); glow(fr,sx,sy,int(S*.7),'ffc060',.28); cv2.circle(fr,(int(sx),int(sy)),int(S*.105),bgr('fff6d8'),-1,cv2.LINE_AA); cm.put(fr,Y('p1',lambda:over(cloud(W*.2,H*V(.46,.50),W*.8,H*V(.13,.08),15,tones=CG),)),.12,ox=q*40); gy=H*V(.79,.80)
    cm.put(fr,Y('p2',lambda:lay(lambda c:(treeline(c,H*V(.665,.68),S*.09,'a8604a',4),hay(c,H*V(.66,.675),'e8a050','8a5a34','ffd080',5,W*.66,1100)))),.5); cm.put(fr,Y('p3',lambda:lay(lambda c:(bale(c,W*V(.86,.90),gy-S*.03,S*.12,'e0a848','8a5428','ffe8a0',4),grass(c,gy-S*.03,S*.026,V(1100,800),4,'b88a3c','4a3a24',('fff0c0','ff9a7a'))))),1); ph=t*9
    x=W*(V(.36,.30)+V(.26,.30)*q); act(fr,cm,1,x,gy+S*.01,S*V(.44,.42),lambda c:(kid(c,'he',58,ph,dict(top='e8dcc0',top2='c0a888',hair='6a3a22')),kid(c,'she',22,ph*1.05+1.3,dict(top='ff8a6a',top2='d8604c',hair='a85a34'),.56),(c.save(),c.translate(-40,-3-5*abs(math.sin(ph*.62))),c.scale(.95,.95),hound(c,ph*1.1),c.restore())),rim='fff0b0',side=1,k=1,wide=3.2,shade=('6a2a2a',.12))
    s=math.sin(t*1.3); act(fr,cm,1,W*V(.12,.14),gy-S*.02,S*V(.40,.36),lambda c:(fig(c,'he',-9,1,pal=HE2,hands=((-4,-48),(12,-66)),elb=(-1,-1),knee=(-1,-1),tilt=2*s),fig(c,'she',9,1,pal=SHE2,hands=((8,-50),(-12,-56)),elb=(-1,1),knee=(-1,-1),hair=(-5+s,25),skirt=(-2*s,2),tilt=-3+2*s)),rim='fff0b0',side=1,k=1,shade=('6a2a2a',.12)) if t>73.1 else None
    motes(fr,t,26,'ffe9a0',size=5,a=.8,y0=.5,y1=.9); return fr,e
# ---- 16 some years the rain lied
def s_years(t):
    fr=base(); e=M.level(t); q=(t-77.2)/9.6; cm=Cam(1.0+.12*ez(q),fx=cx,fy=H*.68,dx=-10+20*q); a=ez((t-79.2)/.9); b=ez((t-82.4)/1.4); hy=H*V(.62,.64); gy=H*V(.81,.82)
    def ly(p,st,tn,cy,h): cm.put(fr2,Y(p+'0',lambda:sky(st)),.04); cm.put(fr2,Y(p+'1',lambda:over(cloud(W*.15,H*cy,W*.9,H*V(.2,.11)*h,sum(map(ord,p)),tones=tn),cloud(W*.9,H*cy,W*.8,H*V(.18,.10)*h,sum(map(ord,p))+1,tones=tn))),.12,ox=q*60) if tn else None
    O=[]
    for p,w,st,tn,cy,h,g in (('q',1-a,ST,CS,V(.42,.46),1.6,('5f8a5c','142a28','9ab870')),('r',a*(1-b),[(0,'d8a868'),(.4,'f0c888'),(.8,'ffe0b0'),(1,'ffe0b0')],None,.5,1,('d8b070','8a5c3c','f0d09a')),('s',b,NT,CN,V(.58,.60),1,('8a9458','1c2a28','d8b860'))):
        if w<=.01: continue
        fr2=base(); ly(p,st,tn,cy,h)
        if p=='r': x,y=cm.pt(W*V(.72,.74),H*V(.24,.30),.06); glow(fr2,x,y,int(S*.6),'fff4d0',.8); cv2.circle(fr2,(int(x),int(y)),int(S*.075),(240,252,255),-1,cv2.LINE_AA)
        def gg(c):
            treeline(c,hy+S*.01,S*.07,{'q':'2c4a4c','r':'b08a60','s':'17394a'}[p],4); hay(c,hy,g[0],g[1],g[2],5,cx,1500)
            if p=='r':
                r=np.random.default_rng(2)
                for _ in range(70):
                    z=r.random()**1.3; x,y=r.uniform(0,W),hy+S*.03+z*(H-hy); c.move_to(x,y)
                    for _ in range(4): x+=S*r.uniform(-.05,.05)*(.3+z); y+=S*r.uniform(-.005,.02)*(.3+z); c.line_to(x,y)
                    c.set_line_width(1+4*z); col(c,'5a3a2a',.6); c.stroke()
        cm.put(fr2,Y(p+'2',lambda:lay(gg)),.7); rain(fr2,t,V(260,240),'b8d8e8',.55*(1-a)) if p=='q' else None; O.append((w,fr2))
    fr=np.clip(sum(f.astype(np.float32)*w for w,f in O)/sum(w for w,_ in O),0,255).astype(np.uint8)
    k=ez((t-82.0)/2.6); hd=ez((t-84.2)/.6); s=math.sin(t*1.3); sd=('0c202c',.28*(1-a)+.28*b)
    def pr(c):
        shadowe(c,40,.5); xs=9+75*(1-k); st_=math.sin(t*7)*(k<.98)*(k>.01); fig(c,'he',-9,0,pal=HE2,hands=((-13,-48),(4+5*hd,-48)),tilt=-5+4*k+2*hd,lean=0); fig(c,'she',xs,0 if k>.93 else -1,pal=SHE2,hands=((-13+0*hd,-48),(13,-47)) if k>.93 else ((-5,-52),(5,-50)),hair=(3+2*s,25),tilt=-7*hd,lean=-2*hd,feet=((-4.5-6*st_,-1.5),(4.5+6*st_,-1.5)),skirt=(s,1)) if k>.01 else None
    act(fr,cm,1,cx,gy,S*V(.47,.46),pr,rim='fff0c0',side=1,k=.9,wide=3.2,shade=sd); motes(fr,t,22,'f0d8a0',size=4,a=.6*a,y0=.4,y1=.9); return fr,e
# ---- 17 June, hay coming down
def s_june(t):
    fr=base(); e=M.level(t); q=(t-86.8)/8.5; cm=Cam(1.06,dx=-80+160*ez(q),fy=H*.7); cm.put(fr,Y('t0',lambda:sky(DY)),.04); cm.put(fr,Y('t1',lambda:over(cloud(W*.22,H*V(.42,.44),W*.6,H*V(.26,.15),25,tones=CW),cloud(W*.85,H*V(.50,.50),W*.7,H*V(.22,.12),27,tones=CW))),.15,ox=q*40); hy=H*V(.62,.62); gy=H*V(.81,.81)
    def g_(c):
        treeline(c,hy,S*.10,'4f8a5c',4,'b8e08a'); hay(c,hy,'f0d070','b08a3c','fff0a8',5,W*.6,1700)
        x,y=W*V(.86,.80),hy+S*.02; poly(c,[(x-S*.13,y),(x-S*.13,y-S*.13),(x-S*.09,y-S*.21),(x,y-S*.26),(x+S*.09,y-S*.21),(x+S*.13,y-S*.13),(x+S*.13,y)],'c0503c'); c.move_to(x-S*.14,y-S*.125); c.line_to(x-S*.095,y-S*.212); c.line_to(x,y-S*.265); c.line_to(x+S*.095,y-S*.212); c.line_to(x+S*.14,y-S*.125); c.set_line_width(S*.012); col(c,'fff0e0'); c.stroke(); c.rectangle(x-S*.045,y-S*.10,S*.09,S*.10); col(c,'7a2a28'); c.fill(); c.rectangle(x-S*.045,y-S*.10,S*.09,S*.10); c.move_to(x-S*.045,y-S*.10); c.line_to(x+S*.045,y); c.move_to(x+S*.045,y-S*.10); c.line_to(x-S*.045,y); c.set_line_width(4); col(c,'fff0e0'); c.stroke()
        for X,Yy,r in ((.12,.05,.045),(.34,.07,.055),(.56,.045,.038),(.97,.12,.08)): bale(c,W*X,hy+S*Yy+S*.03,S*r,seed=int(X*50))
    cm.put(fr,Y('t2',lambda:lay(g_)),.6); x=-W*V(.12,.35)+W*V(.80,1.0)*(q*.6+.4*ez(q)); b=S*.0025*math.sin(t*12); act(fr,cm,1,x,gy+S*.0,S*V(.30,.28),lambda c:(shadowe(c,175,.4,'5a3a10'),c.translate(0,0),truck(c,x/S*9,people=[(-2,SHE2),(22,HE2)],hay=True,glass='a8dce0')),rim='fff6d0',side=1,wide=3.3,tall=1.6,k=.5)
    X,Yy=cm.pt(x,gy); r=np.random.default_rng(3)
    for k in range(26):   # hay and dust behind the truck
        g=((t*.9+k/26)%1); px=X-S*V(.42,.40)-S*.45*g*(.6+.6*r.random()); py=Yy-S*(.03+.16*r.random()*g); glow(fr,px,py,int(S*(.02+.05*g)),'f0d8a0',.22*(1-g)); a=t*5+k; l=S*.012; cv2.line(fr,(int(px),int(py-S*.02)),(int(px+math.cos(a)*l),int(py-S*.02+math.sin(a)*l)),bgr('d8a030'),2,cv2.LINE_AA) if g>.05 else None
    cm.put(fr,Y('t3',lambda:lay(lambda c:grass(c,H*V(.94,.92),S*.06,V(460,320),6,'d0a83c','8a6a28',('fff6e0','ff8a6a','8ac8f0')))),1.4); motes(fr,t,20,'fffbe0',size=4,a=.7,y0=.3,y1=.9); return fr,e
# ---- 18 shoes off
def shoe(c,h='c0503c'): smooth(c,[(-16,-4),(-15,-13),(-8,-14),(-3,-8),(8,-6),(17,-2),(17,3),(-16,3)]); col(c,h); c.fill(); rrect(c,-17,2,35,3.4,1.5); col(c,'fff0dc'); c.fill(); rrect(c,-16,3,8,7,1.5); col(c,'7a2f28'); c.fill(); c.move_to(-9,-13); c.curve_to(-4,-10,-3,-9,-2,-8); c.set_line_width(1.4); col(c,'ffd8a0'); c.stroke()
def s_shoes(t):
    fr=base(); e=M.level(t); q=(t-95.3)/4.9; cm=Cam(1.03+.05*ez(q),dx=-14+28*q,fx=cx,fy=H*.7); cm.put(fr,Y('v0',lambda:sky(SS)),.04); sx,sy=cm.pt(W*V(.84,.80),H*V(.44,.52),.06); glow(fr,sx,sy,int(S*.6),'ffc060',.30); cv2.circle(fr,(int(sx),int(sy)),int(S*.09),bgr('fff6d8'),-1,cv2.LINE_AA); gy=H*V(.765,.81)
    cm.put(fr,Y('v1',lambda:soft(lay(lambda c:(treeline(c,H*V(.60,.63),S*.12,'a8604a',4),hay(c,H*V(.59,.62),'e8a050','7a4a2c','ffd080',5,W*.56,900))),6)),.5); cm.put(fr,Y('v2',lambda:lay(lambda c:hay(c,gy-S*.07,'d89a4a','5a3424','ffd080',7,W*.56,1800,a=.10))),1)
    act(fr,cm,1,W*V(.17,.02),gy-S*.02,S*V(.52,.60),lambda c:(shadowe(c,175,.5,'3a1a10'),truck(c,.4,glass='ffb870')),rim='fff0c0',side=1,wide=2.9,tall=1.25,k=.7,shade=('5a2420',.12)); 
    b=beat(t); s=math.sin(math.pi*b/2); st=1.8*math.sin(math.pi*b); act(fr,cm,1,W*V(.70,.70),gy+S*.02,S*V(.62,.62),lambda c:(shadowe(c,44,.5,'3a1a10'),dance(c,b,11,False,HE2,BARE(SHE2) if t>95.75 else SHE2)),rim='fff0b8',side=1,k=1,wide=2.6,tall=1.5,shade=('5a2420',.10))
    for k,(x1,y1,t1,h) in enumerate(((V(.50,.36),.018,95.75,.0),(V(.575,.52),-.006,96.15,.6))):
        g=(t-t1)/.75
        if g<0: continue
        g=min(1,g); x0,y0=W*V(.70,.68),gy-S*.06; x=x0+(W*x1-x0)*g; y=y0+(gy+S*y1-y0)*g-S*.42*4*g*(1-g)*.6; X,Yy=cm.pt(x,y); z=S*.0038; an=(1-g)*-7+(0 if g<1 else .0)-.05; g>=1 and dyn(fr,X,Yy+6*z,70*z,30*z,lambda c:(c.scale(z,z),shadowe(c,24,.5,'3a1a10'))); dyn(fr,X,Yy,60*z,60*z,lambda c:(c.scale(z,z),c.rotate(an),shoe(c)))
    cm.put(fr,Y('v3',lambda:lay(lambda c:grass(c,H*V(.955,.93),S*.07,V(420,300),6,'c88a3c','5a3424',('fff0c0','ff9a7a')))),1.4); motes(fr,t,26,'ffe9a0',size=5,a=.8,y0=.3,y1=.9); return fr,e
# ---- 19 ten years melt in a puddle
def s_puddle(t):
    fr=base(); e=M.level(t); q=(t-100.2)/5.5; cm=Cam(1.12-.07*ez(q),fx=cx,fy=H*V(.62,.66)); cm.put(fr,Y('w0',lambda:sky([(0,'3a5a86'),(.35,'a88a98'),(.55,'ff9a6a'),(.7,'ffc878'),(1,'ffc878')])),.04); cm.put(fr,Y('w1',lambda:cloud(W*.25,H*V(.34,.40),W*.8,H*V(.13,.07),15,tones=CG)),.12,ox=q*30); hy=H*V(.42,.52); gy=H*V(.488,.59); ex,ey,rx,ry=cx,H*V(.675,.715),W*V(.34,.50),H*V(.168,.118); h=S*V(.36,.42)
    cm.put(fr,Y('w2',lambda:lay(lambda c:(treeline(c,hy,S*.09,'8a4a4a',4),))),.6)
    def wt(c): c.rectangle(-PX,gy-S*.03,LW,LH); lin(c,0,gy,0,ey+ry,[(0,'ffd890',1),(.45,'f0905c',1),(1,'4a5a86',1)]); c.fill()
    cm.put(fr,Y('w3',lambda:lay(wt)),1); k=ez((t-101)/2); b=beat(t)
    act(fr,cm,1,cx,gy+S*.040,h*1.0,lambda c:dance(c,b,11,False,HE,SHE),rim='fff6c8',side=-1,k=1,flip=True,a=.95,wide=2.8); X,Yy=cm.pt(cx,ey); glow(fr,X,Yy,int(S*.42),'ffe08a',.18+.30*k)
    for j in range(3): g=((t*.35+j/3)%1); cv2.ellipse(fr,(int(X),int(Yy)),(int(rx*(.2+.85*g)),int(ry*(.2+.85*g))),0,0,360,tuple(int(v) for v in np.array(bgr('ffe8b8'))*1),1 if g>.6 else 2,cv2.LINE_AA) if False else None
    def ld(c):
        s,c2=new(); hay(c2,hy,'d8905a','4a2c30','ffc878',5,cx,2000); c2.set_operator(C.OPERATOR_CLEAR); r=np.random.default_rng(3); pts=[(ex+math.cos(a)*rx*r.uniform(.86,1.04),ey+math.sin(a)*ry*r.uniform(.86,1.04)) for a in np.linspace(0,6.283,16,endpoint=False)]; smooth(c2,pts); c2.fill(); c2.set_operator(C.OPERATOR_OVER); smooth(c2,pts); c2.set_line_width(S*.010); col(c2,'3a2028',.8); c2.stroke(); c2.save(); c2.translate(0,3); smooth(c2,pts); c2.set_line_width(2); col(c2,'ffe0a0',.8); c2.stroke(); c2.restore()
        for _ in range(120): a=r.uniform(0,6.283); x,y=ex+math.cos(a)*rx*1.05,ey+math.sin(a)*ry*1.08; l=S*r.uniform(.015,.05); c2.move_to(x,y+4); c2.curve_to(x,y-l*.5,x+r.uniform(-.2,.2)*l,y-l*.8,x+r.uniform(-.4,.4)*l,y-l); c2.set_line_width(3); col(c2,('a87a3c','6a4a30')[r.integers(2)]); c2.stroke()
        c.set_source_surface(s,-PX,-PY); c.paint()
    cm.put(fr,Y('w4',lambda:lay(ld)),1); act(fr,cm,1,cx,gy+S*.018,h,lambda c:(shadowe(c,44,.5,'3a1a10'),dance(c,b,11,False,HE2,BARE(SHE2))),rim='fff0b8',side=-1,k=1,wide=2.8,shade=('4a2430',.15)); motes(fr,t,26,'ffe9a0',size=4,a=.8,y0=.3,y1=.9); return fr,e
# ---- 20 the family ballroom
def famx(fr,cm,t,gy,z):
    if z<0:
        x=W*V(.875,.87); cm.put(fr,Y('fx',lambda:lay(lambda c:bale(c,x,gy-S*.012,S*V(.10,.10),'d0a04a','4a4230','ffe9a8',6))),.95)
        b=beat(t); act(fr,cm,.95,x+S*.02,gy-S*V(.205,.205),S*V(.30,.30),lambda c:[(c.save(),c.translate(a,0),c.scale(.58,.58),fig(c,w_,0,-1,pal=dict(HE,cow=None,top='e8dcc0',top2='c0a888',hair='6a3a22') if w_=='he' else dict(SHE,top='ff8a6a',top2='d8604c',hair='a85a34'),hip=(0,-4),legs=False,hands=((-11,-32+3*abs(math.sin(b*math.pi))),(-9,-32-3*abs(math.sin(b*math.pi)))),tilt=5*math.sin(b*math.pi/2+j),hair=(3,22)),c.restore()) for j,(a,w_) in enumerate(((-9,'he'),(13,'she')))],rim='fff0b8',side=-1,k=1,shade=('0a2434',.2),wide=1.6,tall=1.2)
    else: act(fr,cm,1,W*V(.44,.32),gy+S*.035,S*V(.40,.40),lambda c:(shadowe(c,28,.5),c.scale(1,1),hound(c,t*3,sit=True)),rim='ffe8a0',side=-1,k=.8,shade=('0a2434',.25),wide=1.2,tall=.9)
def s_family(t): return ball(t,'x',105.7,4.6,st=[(0,'0a2038'),(.3,'1c4a68'),(.55,'5a8a92'),(.72,'d8a878'),(.80,'ff9a5a'),(1,'ffc27a')],pm=HE2,pw=BARE(SHE2),gx=(.15,.10),cxx=(.60,.60),dz=(1.10,-.08),extra=famx,bal=((.35,.0,.034),),turn=False)
# ---- 21 the fireflies make the chandelier
CP=chandpts()
def s_chand(t):
    fr=base(); e=M.level(t); q=(t-110.3)/4.8; cm=Cam(1.12-.10*ez(q),fx=cx,fy=H*.75,dy=S*.03*(1-q)); nsky(fr,cm,'y',LT,700,91,CL_,V(.70,.68),ox=q*30,milky=True); hy=H*V(.70,.69); gy=H*V(.815,.815)
    cm.put(fr,Y('y1',lambda:lay(lambda c:(treeline(c,hy+S*.01,S*.08,'0f2c3a',6),hay(c,hy,'5a7050','081820','a89850',7,cx,1500)))),.7); r=np.random.default_rng(5); X0,Y0,R=cx,H*V(.075,.215),S*V(.46,.50); k0=(t-110.0)/2.3; x,y=cm.pt(X0,Y0+R*.55,.5); on=ez((t-111.6)/1); glow(fr,x,y,int(S*.62),'ffe08a',.40*on*(1+.3*e)); pool(fr,cx,gy,W*V(.36,.62),S*.12,'ffd878',.55*on)
    for i,(a,b) in enumerate(CP):
        d,u,v,p=r.random(4); k=ez((k0-d*.45)/.6); sw=.02*math.sin(t*1.1); tx,ty=X0+(a+sw*b)*R,Y0+b*R; sx,sy=W*u,H*(.55+.4*v)+S*.02*math.sin(t*2+p*9); xx=sx+(tx-sx)*k+S*.10*math.sin(math.pi*k)*math.sin(p*20); yy=sy+(ty-sy)*k; X,Yy=cm.pt(xx,yy,.5); tw=.72+.28*math.sin(t*(2+2*p)+p*20); glow(fr,X,Yy,int(S*.022),'eaff8a',.60*tw); glow(fr,X,Yy,int(S*.0085),'fffbe0',tw)
    couple(fr,cm,1,cx,gy,S*V(.37,.42),beat(t),HE2,SHE2,rim='fff6c0',side=1,sk=0,shade=('0a2434',.30*(1-on)+.08),turn=False); cm.put(fr,Y('y2',lambda:lay(lambda c:grass(c,H*V(.965,.93),S*.05,V(420,300),9,'16343a','07141c',('d8b45a',)))),1.4); return fr,e
# ---- 22 the years turn over the same field
def s_turn(t):
    fr=base(); e=M.level(t); q=(t-115.1)/5; cm=Cam(1.06,dx=0,fx=cx,fy=H*.7); ph=q*2.999; i=min(2,int(ph)); f=ph-i; hy=H*V(.655,.665); gy=H*V(.80,.81)
    SE=[('A',[(0,'2a1c40'),(.4,'7a4a68'),(.7,'f08a5a'),(1,'ffc87a')],('c86a3a','4a2028','ffb060'),'b8482f','ff9a50'),('B',[(0,'142040'),(.4,'3a5688'),(.75,'a8b8d8'),(1,'f0dce0')],('a4b8d8','4a6494','d4e0f4'),'7a90b0','f4faff'),('C',[(0,'0f3450'),(.4,'3a8a98'),(.75,'c8e0b0'),(1,'ffe8b0')],('7ab868','1c4a3a','c8e88a'),'4a8a58','ffc0d0')]
    def view(j):
        p,st,g,tr,rm=SE[j]; o=base(); cm.put(o,Y('z'+p+'0',lambda:sky(st)),.04); cm.put(o,Y('z'+p+'1',lambda:cv2.convertScaleAbs(stars(420,95+j,.55,milky=False),alpha=.8)),.05); a=q*3.14*1.0; mx,my=cx-W*V(.44,.40)*math.cos(a),H*V(.50,.50)-H*V(.34,.22)*math.sin(a); glow(o,mx,my,int(S*.26),'e8f4ff',.5); cv2.circle(o,(int(mx),int(my)),int(S*.05),(226,246,250),-1,cv2.LINE_AA)
        cm.put(o,Y('z'+p+'2',lambda:lay(lambda c:(treeline(c,hy,S*.10,tr,4,rm),hay(c,hy,*g,5,cx,1500),tree(c,W*V(.82,.88),gy-S*.03,S*V(.45,.42),'2a2028',tr if p!='B' else '9ab0cc',6,rm)))),.8); return o
    fr=view(i); w=ez((f-.80)/.20)
    if w>0 and i<2: fr=cv2.addWeighted(fr,1-w,view(i+1),w,0)
    X,Yy,u=trk(fr,cm,.85,W*V(.20,.14),gy-S*.02,S*V(.27,.22)); lampson(fr,X,Yy,u,.75,e=e); k=q; P=dict(HE2,hair=mix('7a6a62','e6e6ee',k)); Q=dict(SHE2,hair=mix('9a5a3a','e2e2ee',k)); couple(fr,cm,1,W*V(.58,.58),gy+S*.012,S*V(.42,.44),beat(t),P,Q,shade=('0a2434',.18)); 
    j=i+w if i<2 else 2; a0,a1,a2=max(0,1-j),max(0,1-abs(j-1)),max(0,j-1)
    if a0>.05: petals(fr,t,int(40*a0),('ff9a50','e0603a','ffc060'),wind=90,fall=80,size=12)
    if a1>.05: snow(fr,t,160,a=.9*a1)
    if a2>.05: petals(fr,t,int(36*a2),('ffd8e4','ffb8cc','ffffff'),seed=9,wind=60,fall=50,size=9); flies(fr,t,20,24,.4,.85,a=a2)
    return fr,e
# ---- 23 on the tailgate
def s_tail(t):
    fr=base(); e=M.level(t); q=(t-120.1)/5.9; cm=Cam(1.0+.11*ez(q),fx=cx,fy=H*.6); nsky(fr,cm,'T',LT,620,101,CL_,V(.66,.67),ox=q*30); X,Yy=cm.pt(W*V(.5,.5),H*V(.27,.32)-S*.03*q,.06); R=S*V(.165,.19); glow(fr,X,Yy,int(R*2.7),'ffe6b0',.55+.15*e); cv2.circle(fr,(int(X*16),int(Yy*16)),int(R*16),bgr('ffefc8'),-1,cv2.LINE_AA,4); [cv2.circle(fr,(int((X+a*R)*16),int((Yy+b*R)*16)),int(R*r*16),bgr('f4dcae'),-1,cv2.LINE_AA,4) for a,b,r in ((-.35,-.25,.20),(.30,.30,.26),(.40,-.35,.11),(-.15,.45,.13),(.02,-.05,.10))]
    hy=H*V(.69,.70); cm.put(fr,Y('T1',lambda:lay(lambda c:(treeline(c,hy,S*.09,'0f2c3a',6),hay(c,hy,'4a6a5c','081820','a8a070',7,cx,1300)))),.6); y0=H*V(.70,.76); u=S*V(.0082,.0078)
    def tg(c):
        c.save(); c.translate(cx,y0); c.scale(u,u); [(rrect(c,s*52-9,14,18,30,5),col(c,'08070e'),c.fill()) for s in (-1,1)]
        for s in (-1,1): rrect(c,s*58-8,-24,16,40,4); lin(c,0,-24,0,16,[(0,'d86a48',1),(1,'5a1c26',1)]); c.fill(); c.arc(s*58,-2,4,0,7); col(c,'ff5a40'); c.fill()
        rrect(c,-52,2,104,8,2); lin(c,0,2,0,10,[(0,'f08a62',1),(1,'8a2f2c',1)]); c.fill(); rrect(c,-52,10,104,5,2); col(c,'4a1820'); c.fill(); rrect(c,-64,24,128,7,3); col(c,'a8a0a8'); c.fill(); c.restore()
    cm.put(fr,Y('T2',lambda:lay(tg)),1); s=math.sin(t*1.2); g=ez((t-122.6)/1.2); act(fr,cm,1,cx,y0+u*2,S*V(.52,.54),lambda c:(seat(c,'he',-10,g,s),seat(c,'she',9,g,s)),rim='ffeec0',side=1,k=1,wide=2.2,tall=1.3,shade=('0a2030',.22)); flies(fr,t,26,26,.4,.9); return fr,e
def seat(c,w_,x,g,s):
    P=dict(HE2,hair='a89c98') if w_=='he' else dict(SHE2,hair='b89080'); sg=1 if w_=='he' else -1
    for a in (-4,4): tap(c,(x+a,2),(x+a+1.5*math.sin(s*2+a),17),2.6,2,P['leg2'] if w_=='he' else P['leg'])
    if w_=='he': smooth(c,[(x-11,3),(x-11,-6),(x-6,-9),(x+6,-9),(x+11,-6),(x+11,3)]); col(c,P['leg']); c.fill()
    else: smooth(c,[(x-15,3.5),(x-13,-5),(x-5,-11),(x+5,-11),(x+13,-5),(x+15,3.5)]); col(c,P['top']); c.fill()
    fig(c,w_,x,0,hip=(0,-3),lean=sg*(1+3*g),tilt=sg*(3+7*g),hands=((-12,-5),(6 if w_=='he' else 12,-5)),hair=(-2+s,24),legs=False,skirt=(0,-2),pal=P)
# ---- 24 the barn, one lamp gone dim (follow card first)
def s_barn(t):
    fr=base(); e=M.level(t); q=(t-126)/8.1; cm=Cam(1.0+.13*ez(q),fx=cx,fy=H*V(.58,.64)); gy=H*V(.76,.76); h=S*V(.52,.52)
    def bg(c):
        c.rectangle(-PX,-PY,LW,LH); lin(c,0,0,0,gy,[(0,'1c1a26',1),(1,'4a3430',1)]); c.fill(); r=np.random.default_rng(3); w=S*.075
        for k in range(-3,int(LW/w)+1): c.rectangle(-PX+k*w,-PY,w-3,gy+PY); col(c,('5a4038','4c3632','664840')[r.integers(3)],.55); c.fill(); (c.rectangle(-PX+k*w-3,-PY,4,gy+PY),col(c,'9fd0d8',.55),c.fill()) if r.random()<.35 else None
        for s in (-1,1): poly(c,[(cx+s*S*.86,-PY),(cx+s*S*.94,-PY),(cx+s*S*.94,gy),(cx+s*S*.86,gy)],'2c2024')
        poly(c,[(-PX,H*.10),(W+PX,H*.10),(W+PX,H*.10+S*.05),(-PX,H*.10+S*.05)],'2c2024'); [poly(c,[(cx+s*S*.88,H*.10+S*.24),(cx+s*S*.60,H*.10+S*.04),(cx+s*S*.67,H*.10+S*.04),(cx+s*S*.88,H*.10+S*.30)],'2c2024') for s in (-1,1)]
        c.rectangle(-PX,gy-S*.05,LW,LH); lin(c,0,gy-S*.05,0,H,[(0,'7a5a40',1),(1,'1a1218',1)]); c.fill(); [(lambda x,y,a,l:(c.move_to(x,y),c.line_to(x+math.cos(a)*l,y+math.sin(a)*l),c.set_line_width(2.4),col(c,('e0b060','8a6438')[r.integers(2)],.6),c.stroke()))(r.uniform(-PX,W+PX),gy-S*.04+r.random()**1.4*S*.5,r.uniform(-.4,.4),S*r.uniform(.01,.04)) for _ in range(500)]
        for x,y,s_ in ((V(.13,.0),0,.12),(V(.225,.16),.03,.10),(V(.88,1.0),0,.13)): bale(c,W*x,gy+S*y,S*s_,'c8984a','4a3428','f0cc80',int(x*50))
    cm.put(fr,Y('B0',lambda:lay(bg)),.8); dm=ez((t-131.9)/.5); fk=(1-dm)*(1 if t<131.2 else .45+.55*(math.sin(t*37)>-.2)) if t<132.5 else .0; on=ez((t-128.7)/.5)
    act(fr,cm,.95,cx,gy+S*.01,h,lambda c:(shadowe(c,80,.7),truckfront(c,'a84a38','5a2428','d88a68',lamps=(on,.1+on*fk))),rim='bfe0e0',side=-1,shade=('181420',.40-.15*on),k=.5,wide=1.7,tall=1.5); u=h/100*(1+(cm.z-1)*.95); X,Yy=cm.pt(cx,gy+S*.01,.95); lampflare(fr,X-39*u,Yy-51*u,10*u,on*(.9+.2*e),t); fk*on>.02 and lampflare(fr,X+39*u,Yy-51*u,10*u,on*fk*.9,t); pool(fr,X-20*u,gy+S*.10,S*.6,S*.16,'f2c45a',.4*on)
    s=math.sin(t*1.1); g=130*(1-ez((t-127.9)/2.2)); wk=2.4*math.sin(t*8)*(g>2); act(fr,cm,1.15,cx,H*V(.815,.855),S*V(.44,.46),lambda c:(shadowe(c,40,.6),fig(c,'he',-V(68,34)-g,0,feet=((-4.5,-1.5-max(0,wk)),(4.5,-1.5-max(0,-wk))),pal=HE3,tilt=4+s,hands=((-13,-48),(13,-48))),fig(c,'she',V(68,34)+g,0,feet=((-4.5,-1.5-max(0,-wk)),(4.5,-1.5-max(0,wk))),pal=SHE3,tilt=-5+s,hands=((-13,-48),(13,-48)),hair=(-2+s,24),skirt=(s,1))),rim='ffe8a8',side=1,k=1,wide=4,shade=('14101c',.12)); motes(fr,t,26,'ffe0a0',size=3,a=.7,y0=.1,y1=.85); return fr,e
# ---- 25 our girl's in white
def hallin(c,fl):
    c.rectangle(-PX,-PY,LW,LH); lin(c,0,0,0,fl,[(0,'2a1c30',1),(1,'7a4a48',1)]); c.fill(); [(c.rectangle(k*S*.09,-PY,3,fl+PY),col(c,'1c1024',.45),c.fill()) for k in range(-3,26)]
    for x in (V(.17,.0),V(.34,.27),V(.66,.73),V(.83,1.0)): X=W*x; rrect(c,X-S*.075,fl-S*.55,S*.15,S*.36,S*.07); col(c,'f4dcc0'); c.fill(); rrect(c,X-S*.062,fl-S*.537,S*.124,S*.334,S*.06); lin(c,0,fl-S*.54,0,fl-S*.2,[(0,'0f2c48',1),(1,'4a8a98',1)]); c.fill(); c.rectangle(X-3,fl-S*.537,6,S*.334); c.rectangle(X-S*.06,fl-S*.36,S*.12,5); col(c,'f4dcc0'); c.fill()
    c.rectangle(-PX,fl,LW,LH); lin(c,0,fl,0,H+PY,[(0,'c88a58',1),(1,'4a2830',1)]); c.fill(); [(c.move_to(cx+k*S*.12,fl),c.line_to(cx+k*S*.34,H+PY),c.set_line_width(2.5),col(c,'5a3030',.5),c.stroke()) for k in range(-9,10)]; c.rectangle(-PX,fl-S*.03,LW,S*.03); col(c,'f4dcc0'); c.fill()
def s_wed(t):
    fr=base(); e=M.level(t); q=(t-134.1)/4.2; cm=Cam(1.02+.10*ez(q),fx=cx,fy=H*.65,dx=-14+28*q); fl=H*V(.66,.68); gy=H*V(.80,.80); cm.put(fr,Y('C0',lambda:lay(lambda c:hallin(c,fl))),.6); y0=H*V(.05,.13)
    for k in range(5): p=swag(W*V(.5,.5),y0-S*.05,cx+(k-2)*W*V(.30,.42),y0+S*.10,S*.05,V(12,10)); bulbs(fr,cm,.7,p,t,r=.0055,e=e)
    X,Yy=cm.pt(cx,y0+S*.02,.7)
    for i,(a,b) in enumerate(CP[::2]): glow(fr,X+a*S*.25,Yy+b*S*.20,int(S*.014),'ffd88a',.55); glow(fr,X+a*S*.25,Yy+b*S*.20,int(S*.006),'fffbe0',.9)
    glow(fr,X,Yy+S*.08,int(S*.5),'ffb860',.35); pool(fr,cx,gy,W*V(.34,.6),S*.13,'ffd890',.45)
    cm.put(fr,Y('C1',lambda:lay(lambda c:(crowd(c,fl+S*.03,S*.055,5,'5a3444','ffd0a0',up=0,hats=False,gap=(cx-S*V(.30,.26),cx+S*V(.30,.26)))))),.75) if False else None
    for k in range(V(8,6)):
        s_=-1 if k%2 else 1; x=cx+s_*(S*V(.42,.30)+S*V(.115,.10)*(k//2)); P=dict(HE,cow=None,boot='3a2428',top=('8a6a8a','5a8a8a','c08050','6a7ab0')[k//2],top2='4a3a50') if (k//2+k)%2 else dict(SHE,top=('d8806a','e0b050','8ab0c8','b880b0')[k//2],top2='8a4a50'); w_='he' if (k//2+k)%2 else 'she'; b=beat(t); cl=3*abs(math.sin(math.pi*b)); act(fr,cm,.8,x,fl+S*(.055+.012*(k//2)),S*V(.31,.31),lambda c:(shadowe(c,18,.4,'2a1018'),fig(c,w_,0,-s_,pal=P,hands=((-s_*(9+cl*.4),-64),(-s_*(9-cl*.4),-66)),elb=(-1,-1) if -s_>0 else (1,1),knee=(-1,-1) if -s_>0 else (1,1),tilt=3*math.sin(b*math.pi/2+k),hair=(s_*3,24))),rim='ffe0b0',side=s_*-1,shade=('3a1c30',.25),k=.8)
    b=beat(t); act(fr,cm,1,cx,gy,S*V(.44,.46),lambda c:(shadowe(c,46,.45,'2a1018'),dance(c,b-beat(135.6)+8 if t>135.6 else b,11,t>135.6,GROOM,BRIDE)),rim='fff0d0',side=-1,k=.9,wide=2.8); petals(fr,t,22,('ffffff','ffe0d8','ffd0c0'),wind=20,fall=60,size=8); motes(fr,t,20,'ffe0a0',size=4,a=.7,y0=.1,y1=.8); return fr,e
# ---- 26 "go get the truck"
def s_daddy(t):
    fr=base(); e=M.level(t); q=(t-138.3)/5.3; cm=Cam(1.02+.12*ez(q),fx=cx,fy=H*V(.58,.62),dx=10-20*q); nsky(fr,cm,'D',LT,300,111,None); fl=H*V(.70,.75); dw,dh=S*V(.66,.62),S*V(.62,.74); dx=cx-dw/2; hy=fl-S*.10
    cm.put(fr,Y('D1',lambda:lay(lambda c:(treeline(c,hy,S*.06,'0f2c3a',6),hay(c,hy,'5a7050','0c1e26','a89850',7,cx,700)))),.4); trk(fr,cm,.4,cx+S*.02,hy+S*.055,S*.105,lamp=.2); x,y=cm.pt(cx+S*.05,hy-S*.02,.4); glow(fr,x,y,int(S*.22),'cfeef0',.15+.2*ez((t-141.8)/1)); flies(fr,t,12,30,.45,.70,x0=.35,x1=.65,size=.7)
    def wl(c):
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-PX,-PY,LW,LH); c.rectangle(dx,fl-dh,dw,dh); lin(c,0,0,0,fl,[(0,'2a1c30',1),(1,'8a5450',1)]); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING); [(c.rectangle(k*S*.09,-PY,3,fl+PY),col(c,'1c1024',.4),c.fill()) for k in range(-3,26) if not dx-20<k*S*.09<dx+dw+20]
        for s in (-1,1): x=cx+s*dw*.5; poly(c,[(x,fl-dh),(x+s*S*.17,fl-dh-S*.05),(x+s*S*.17,fl+S*.06),(x,fl)],'a86a50'); poly(c,[(x+s*S*.03,fl-dh+S*.05),(x+s*S*.14,fl-dh+S*.02),(x+s*S*.14,fl-dh*.55),(x+s*S*.03,fl-dh*.55)],'8a5040')
        c.rectangle(dx-16,fl-dh-18,dw+32,18); col(c,'f4dcc0'); c.fill(); c.rectangle(dx-16,fl-dh,16,dh); c.rectangle(dx+dw,fl-dh,16,dh); c.fill(); c.rectangle(-PX,fl,LW,LH); lin(c,0,fl,0,H,[(0,'c88a58',1),(1,'4a2830',1)]); c.fill(); [(c.move_to(cx+k*S*.12,fl),c.line_to(cx+k*S*.32,H+PY),c.set_line_width(3),col(c,'5a3030',.5),c.stroke()) for k in range(-9,10)]
        r=np.random.default_rng(3)
        for k in range(150): a=k/149; x=dx-20+(dw+40)*a; y=fl-dh-S*.03-S*.05*math.sin(math.pi*a)+r.normal(0,S*.010); c.arc(x,y,S*r.uniform(.008,.017),0,7); col(c,('fffaf2','ffd0c8','6a9a62','8ab878')[r.integers(4)]); c.fill()
    cm.put(fr,Y('D2',lambda:lay(wl)),1); p=swag(-S*.02,H*V(.06,.15),W+S*.02,H*V(.06,.15),S*.06,V(18,12)); bulbs(fr,cm,1,p,t,r=.007,e=e); pool(fr,cx,H*.82,W*.5,S*.16,'ffd890',.28)
    s=math.sin(t*1.5); g=ez((t-141.6)/.7); gy=H*V(.775,.82)
    act(fr,cm,1.05,cx,gy,S*V(.50,.50),lambda c:(shadowe(c,46,.45,'2a1018'),fig(c,'he',-V(16,15),1,pal=dict(HE3,top='f4ead8',top2='c8b8a8',leg='3a4260',leg2='2a3048'),lean=2,tilt=4+s,hands=((18,-62),(16,-59)),elb=(-1,-1),knee=(-1,-1)),fig(c,'she',V(16,15),-1,pal=BRIDE,lean=-1,tilt=-3+s+3*g,hands=((-16,-60),(-16,-60)),elb=(1,1),knee=(1,1),hair=(5+s,25),skirt=(3+s,5))),rim='fff0d0',side=-1,k=.9,wide=3); motes(fr,t,20,'ffe0a0',size=4,a=.7,y0=.1,y1=.8); return fr,e
# ---- 27 take Mama's hand
def s_walk(t):
    fr=base(); e=M.level(t); q=(t-143.6)/4.4; cm=Cam(1.02+.12*ez(q),fx=cx,fy=H*V(.58,.62)); nsky(fr,cm,'W',LT,620,121,CL_,V(.52,.55),ox=q*30,milky=True); hy=H*V(.555,.59); gy=H*V(.79,.82)
    def g_(c):
        treeline(c,hy,S*.07,'0f2c3a',6); hay(c,hy,'5a7858','0a1a22','a8a060',7,cx,1800); n=30; l,r=[],[]
        for k in range(n+1): z=k/n; y=hy+S*.02+z**1.5*(H+PY-hy); m=cx+S*.10*math.sin(z*3)*(1-z); w=S*(.012+.32*z**1.3); l.append((m-w,y)); r.append((m+w,y))
        poly(c,l+r[::-1],'b8a878',.55)
    cm.put(fr,Y('W1',lambda:lay(g_)),.7); trk(fr,cm,.7,cx+S*V(.26,.16),hy+S*.075,S*V(.15,.135),lamp=.35,flip=True); 
    for s in (-1,1):
        p=[(cx+s*S*(.10+.62*(k/7)**1.4),hy+S*.02+S*.56*(k/7)**1.5) for k in range(8)]
        for k,(x,y) in enumerate(p[1:]):
            z=.3+.7*(k/6); X,Yy=cm.pt(x,y,.8); on=ez((t-143.3-.12*(6-k))/.4); u=S*.05*z; dyn(fr,X,Yy-u*.5,u*1.6,u*2,lambda c:(rrect(c,-u*.32,-u*.55,u*.64,u*1.0,u*.16),col(c,'cfe8e0',.45),c.fill(),rrect(c,-u*.32,-u*.62,u*.64,u*.12,u*.04),col(c,'d8d0c0'),c.fill(),c.rectangle(-u*.10,0,u*.2,u*.42),col(c,'fff0d0'),c.fill())); glow(fr,X,Yy-u*.55,int(u*2.4),'ffb850',.6*on*(1+.1*math.sin(t*7+k))); glow(fr,X,Yy-u*.55,int(u*.5),'fff2c4',on)
    ph=(t-143.6)*1.55; act(fr,cm,1,cx,gy-S*.10*q,S*V(.46-.09*q,.48-.09*q),lambda c:(shadowe(c,36,.5),walkers(c,ph,pm=dict(HE3,top='f4ead8',top2='c8b8a8',leg='3a4260',leg2='2a3048'),pw=SHE3)),rim='ffe6a8',side=1,k=1,shade=('0a2030',.12)); flies(fr,t,30,32,.4,.9); return fr,e
# ---- 28 one good headlight, 29 the next dance
def s_one(t): return ball(t,'O',148.0,4.7,st=LT,cl=CL_,pm=HE3,pw=SHE3,one=True,gx=(.16,.10),cxx=(.60,.60),dz=(1.02,.10),milky=True,lampa=lambda t:ez((t-148.1)/.5),bal=((.90,.4,.055),),turn=False)
def nextx(fr,cm,t,gy,z):
    k=ez((t-153.6)/2.6); b=beat(t)
    if z<0:
        for j in range(V(7,5)): x=W*V(.36,.30)+S*V(.155,.15)*j; w_=('he','she')[j%2]; a=ez((t-152.9-.15*j)/.6); P=dict(HE,cow=None if j%4 else 'c8a878',top=('8a6a8a','5a8a8a','c08050','6a7ab0')[j%4]) if w_=='he' else dict(SHE,top=('d8806a','e0b050','8ab0c8')[j%3],top2='8a4a50'); act(fr,cm,.8,x,gy-S*.060,S*V(.27,.25),lambda c:(shadowe(c,18,.4),fig(c,w_,0,0,pal=P,face=0) if False else fig(c,w_,0,(1 if x<W*.55 else -1),pal=P,hands=(((8,-64),(10,-90+4*math.sin(b*3.14))) if x<W*.55 else ((-8,-64),(-10,-90+4*math.sin(b*3.14)))),elb=(-1,-1) if x<W*.55 else (1,1),knee=(-1,-1) if x<W*.55 else (1,1))),rim='ffe8a8',side=-1,shade=('0a2434',.35),a=a); X,Yy=cm.pt(x+(1 if x<W*.55 else -1)*S*.03,gy-S*.060-S*V(.27,.25)*.95,.8); glow(fr,X,Yy,int(S*.05),'ffd070',.75*a); glow(fr,X,Yy,int(S*.015),'fffbe0',a)
    else: couple(fr,cm,1.05,W*(V(1.12,1.25)-V(.31,.45)*k),gy+S*.035,S*V(.44,.43),b*1.0+2,GROOM,BRIDE,shade=('0a2434',.18),turn=False)
def s_next(t): return ball(t,'N',152.7,4.8,st=LT,cl=CL_,pm=HE3,pw=SHE3,one=True,gx=(.11,.02),cxx=(.47,.36),dz=(1.10,-.09),milky=True,extra=nextx,bal=(),turn=False)
# ---- 29b same old moon
def s_moon(t):
    fr=base(); e=M.level(t); q=(t-157.5)/5; cm=Cam(1.0+.12*ez(q),fx=cx,fy=H*V(.56,.62)); nsky(fr,cm,'M',LT,760,131,None,ox=0,milky=True); X,Yy=cm.pt(cx,H*V(.47,.56),.1); R=S*V(.34,.40); glow(fr,X,Yy,int(R*2.2),'ffe0a0',.50+.15*e); cv2.circle(fr,(int(X*16),int(Yy*16)),int(R*16),bgr('ffe9b4'),-1,cv2.LINE_AA,4); [cv2.circle(fr,(int((X+a*R)*16),int((Yy+b*R)*16)),int(R*r*16),bgr('f6d596'),-1,cv2.LINE_AA,4) for a,b,r in ((-.45,-.30,.17),(.42,.05,.20),(.30,-.55,.10),(-.55,.25,.12),(.05,-.72,.06),(-.15,-.62,.08))]
    cm.put(fr,Y('M1',lambda:over(cloud(W*.05,H*V(.62,.68),W*.6,H*V(.12,.07),141,tones=CL_),cloud(W*.97,H*V(.58,.65),W*.55,H*V(.10,.06),143,tones=CL_))),.2,ox=q*50); gy=H*V(.795,.81); f=lambda x:gy+S*.09*((x-cx)/(W*.55))**2
    def hl(c): c.move_to(-PX,H+PY); [c.line_to(x,f(x)) for x in range(-PX,W+PX+20,14)]; c.line_to(W+PX,H+PY); lin(c,0,gy,0,H,[(0,'1c3a3c',1),(1,'050f16',1)]); c.fill(); r=np.random.default_rng(3); [(lambda x,l:(c.move_to(x,f(x)+4),c.line_to(x+r.uniform(-.4,.4)*l,f(x)-l),c.set_line_width(2.4),col(c,('5a7a58','1c3a3c')[r.integers(2)]),c.stroke()))(r.uniform(-PX,W+PX),S*r.uniform(.006,.024)) for _ in range(800)]
    cm.put(fr,Y('M2',lambda:lay(hl)),1); b=beat(t); couple(fr,cm,1,cx,gy+S*.006,S*V(.46,.52),b-beat(160)+8 if t>=160 else b,HE3,SHE3,rim='fff0c0',side=1,shade=('061420',.52),turn=t>=160,sk=0); flies(fr,t,34,36,.4,.92); return fr,e
def s_many(t): return s_valley(t,'Z',162.5,6.6,True)
# ---- 31 till the battery's through
def s_end(t):
    k=ez((t-172.4)/3.2); fr=base(); e=M.level(t); q=(t-169.1)/10.5; cm=Cam(1.10-.09*ez(q),dy=0,fx=W*V(.55,.55),fy=H*.74); nsky(fr,cm,'E',LT,820,151,CL_,V(.665,.665),ox=q*50,milky=True); hy=H*V(.68,.675); gy=H*V(.80,.80)
    cm.put(fr,Y('E1',lambda:lay(lambda c:(treeline(c,hy+S*.01,S*.075,'0c2634',6),))),.35); cm.put(fr,Y('E2',lambda:lay(lambda c:(hay(c,hy,'3a5c54','07141c','8a8a58',7,W*.4,1700),bale(c,W*V(.09,.05),hy+S*.075,S*.055,'8a7a4a','2a3434','c8b880',3)))),.75); X,Yy,u=trk(fr,cm,.8,W*V(.82,.90),gy-S*.028,S*V(.285,.235),flip=True,lamp=1-k,shade=('0a2030',.30+.12*k)); lampson(fr,X,Yy,u,(1-k)*(1-.12*(math.sin(t*19)>.6)*(t>172.6)),s=-1,one=True); lampflare(fr,X,Yy,7*u,.18*k)
    couple(fr,cm,1,W*V(.40,.38),gy+S*.012,S*V(.335,.42),beat(min(t,176.6))*.5+(0),HE3,SHE3,side=1,sk=-25*(1-k),shade=('0a2434',.22+.18*k),turn=False,rim=mix('fff0b8','bfe6e8',k)); flies(fr,t,int(26+26*k),38,.40,.90,size=1+.25*k); cm.put(fr,Y('E3',lambda:lay(lambda c:grass(c,H*V(.965,.93),S*.045,V(420,300),6,'10282f','050f16',('a8a070',)))),1.4); return fr,e
SC=[(6.7,s_hook),(11.6,s_storm),(16.3,s_stage),(20.7,s_leave),(24.7,s_green),(34.5,s_gate),(39.1,s_beams),(43.9,s_lit),(49.0,s_front),(53.9,s_tickets),(59.0,s_noroof),(62.3,s_top),(68.5,s_valley),(73.2,s_can),(77.2,s_kids),(86.8,s_years),(95.3,s_june),(100.2,s_shoes),(105.7,s_puddle),(110.3,s_family),(115.1,s_chand),(120.1,s_turn),(126.0,s_tail),(134.1,s_barn),(138.3,s_wed),(143.6,s_daddy),(148.0,s_walk),(152.7,s_one),(157.5,s_next),(162.5,s_moon),(169.1,s_many),(999,s_end)]
L[0]=[['G',0,0]]; LY=Lyrics(L,skip=(0,),base='fffaf0',hot='ffcf5a',y=H*V(.900,.40),size=V(76,100),maxw=V(.80,.86))
_cur=[None]; TT='Hayfield Ballroom'; BRIGHT=(s_can,s_june,s_kids,s_shoes,s_puddle); CARD=(126.45,129.2); SCARD=(55.6,58.6)
def frame(t):
    i=next(k for k,(b,_) in enumerate(SC) if t<b)
    if _cur[0]!=i: _L.clear(); _cur[0]=i
    fr,e=SC[i][1](t); b=SC[i][0]; X_=.28
    if i<len(SC)-1 and t>b-X_: n,_=SC[i+1][1](t); k=ez((t-b+X_)/X_); fr=cv2.addWeighted(fr,1-k,n,k,0)
    B_=SC[i][1] in BRIGHT; fr=grade(fr,e*(.10 if B_ else .22),bloom=-.05 if B_ else .06)
    if SNIP:
        a=ez((47.6-t)/.4); text(fr,"For the one you still",font('story',70),cx,H*.165,'ffffff',a); text(fr,"slow dance with",font('story',70),cx,H*.165+82,'ffd98f',a)
        if t<64.95: LY.draw(fr,t)
        followsign(fr,t,*SCARD,cx,H*.236,[[('play','Subscribe on YouTube')],[('cam','@g9.vibe on Instagram')]],820,200,M.kick(t),56); cta(fr,t,65.0,TT,'on this channel')
    else:
        a=ez((6.2-t)/.5)
        if t<6.3: x=V(96,cx); y0=H*V(.105,.09); text(fr,'G9 Media presents',font('story',46),x,y0-64,'cfeef0',a*ez((t+.2)/.3),anchor=V('l','m')); [text(fr,w,font('title',int(sz)),x,y0+dy,h,a,anchor=V('l','m')) for w,sz,dy,h in (('Hayfield',V(178,190),0,'ffd98f'),('Ballroom',V(178,190),V(172,190),'fffaf0'))]
        LY.draw(fr,t); followsign(fr,t,*CARD,W*V(.5,.5),H*V(.235,.255),[[(None,'New G9 songs every other day')],[('play','subscribe on YouTube'),('cam','@g9.vibe on Instagram')]],V(1240,980),V(210,180),M.kick(t),V(54,42)); k=ez((t-172.9)/1.0)
        if k>0: f=font('title',V(128,98)); y0=H*V(.065,.13); g=np.clip(1-np.arange(H)/(H*V(.62,.42)),0,1)**.6; fr=(fr*(1-.42*k*g)[:,None,None]).astype(np.uint8); text(fr,TT,f,cx,y0,'ffd98f',k); text(fr,'Created and produced by G9 Media',font('story',V(56,54)),cx,y0+V(168,170),'fffaf0',ez((t-173.6)/.7)); text(fr,'Subscribe for new songs',font('story',V(46,42)),cx,y0+V(246,250),'cfeef0',ez((t-174.3)/.7))
    logo(fr); f=ez((S1-t)/.9); return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__': main(frame,S0,S1)
