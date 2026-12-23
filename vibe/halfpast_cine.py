from actors import *
from lines import load
import functools
SNIP=VERT and os.environ.get('SNIP','1')=='1'
S0,S1=(2843/30,118.6) if SNIP else (0,176.6)
L=load(); M=Music(); cx=W/2
V=lambda a,b:b if VERT else a
BT=[b['time_s'] for b in json.load(open('beats.json'))['beats']]
def beat(t): return float(np.interp(t,BT,range(len(BT)))) if t<BT[-1] else len(BT)-1+(t-BT[-1])/.597
_L={}
def Y(k,fn):
    if k not in _L: _L[k]=fn()
    return _L[k]
def base(): return np.zeros((H,W,3),np.uint8)
def addpoly(fr,pts,h,a,blur=5):
    o=np.zeros((H//4,W//4,3),np.uint8); cv2.fillPoly(o,[np.int32([(p[0]*4,p[1]*4) for p in pts])],bgr(h),cv2.LINE_AA,4); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),blur),(W,H),interpolation=cv2.INTER_LINEAR),alpha=a),fr)
def spinhand(t,a,b,turns,end): k=ez((t-a)/(b-a)); return end-turns*(1-k)
# ---- 1 / 13 the sun is a clock over the sea
HY=H*V(.68,.66)
def sunclock(fr,cm,d,X,Y0,R,mins,hrs,hy=None,e=0,ink='c2264f',cols=('fff3b8','ffb14a','ff5f6d'),a=1):
    x,y=cm.pt(X,Y0,d); z=1+(cm.z-1)*d; r=R*z; glow(fr,x,y,int(r*2.4),cols[1],.55+.25*e); glow(fr,x,y,int(r*1.35),cols[0],.35)
    def f(c):
        if hy is not None: yy=cm.pt(0,hy,1)[1]-y; c.rectangle(-r*1.2,-r*1.2,r*2.4,r*1.2+yy); c.clip()
        c.arc(0,0,r,0,7); lin(c,0,-r,0,r,[(0,cols[0],1),(.5,cols[1],1),(1,cols[2],1)]); c.fill(); clockface(c,0,0,r*1.06,ink=ink,a=.85)
        hand(c,hrs,r*.46,r*.034,ink); hand(c,mins,r*.74,r*.024,ink); c.arc(0,0,r*.055,0,7); col(c,ink); c.fill()
    dyn(fr,x,y,r*2.3,r*2.3,f,a)
def s_sun(t):
    fr=base(); e=M.level(t); cm=Cam(1.0+.10*ez(t/11),dx=-20+40*ez(t/11),dy=6*math.sin(t*.5),fy=HY); sx,sy,R=(W*.66,HY-S*.24,S*.33) if not VERT else (cx,HY-S*.28,S*.37)
    cm.put(fr,Y('a0',lambda:sky([(0,'2b1766'),(.22,'6a2a8c'),(.42,'d4497f'),(.56,'ff7d5e'),(.68,'ffc16b'),(1,'ffc16b')])),.05); cm.put(fr,Y('a1',lambda:cv2.convertScaleAbs(stars(160,8,.3,milky=False),alpha=.7)),.05)
    cm.put(fr,Y('a2',lambda:cloud(W*.2,H*.42,W*.8,H*.13,12,tones=('7a2f86','b8447f','f0706e','ffc08a'))),.12,ox=t*7)
    sunclock(fr,cm,.2,sx,sy,R,spinhand(t,.2,3.4,5,.5),spinhand(t,.2,3.4,5/12,.625),None,e)
    cm.put(fr,Y('a3',lambda:over(cloud(W*.95,HY+10,W*.7,H*.15,31,tones=('8a2f7a','cf4c78','ff8a63','ffe0a0')),cloud(W*.02,HY+12,W*.7,H*.17,33,tones=('8a2f7a','cf4c78','ff8a63','ffe0a0')))),.3,ox=-t*5)
    cm.put(fr,Y('a4',lambda:lay(lambda c:dashsea(c,HY,'d85a78','3a1a5e',2,'ffc9a0',190))),.6); x,y=cm.pt(sx,HY,.4); glitter(fr,t,x,y,H,R*.75,R*1.3,'ffd88a',170,.85)
    jy=HY+S*V(.175,.32)
    def j(c):
        x0=V(W*.44,W*.10)
        for k in range(14): xx=x0+30+k*S*.17; c.rectangle(xx,jy,13,H*.5); col(c,'1a0f36'); c.fill()
        c.rectangle(x0,jy-2,W*1.5,20); col(c,'2b1547'); c.fill(); c.rectangle(x0,jy-2,W*1.5,4); col(c,'ff9a6a',.9); c.fill()
        for k in range(60): c.rectangle(x0+k*34,jy+2,2,16); col(c,'160b2c'); c.fill()
    cm.put(fr,Y('a5',lambda:lay(j)),1); sw=math.sin(t*.9)
    act(fr,cm,1,sx,jy,S*V(.34,.40),lambda c:(fig(c,'he',-9.5,0,tilt=5+2*sw,hands=((-13,-47),(10,-47)),lean=1+sw*.6),fig(c,'she',9.5,0,lean=-3+sw,tilt=-9,hands=((-9,-46.5),(13,-46)),hair=(5+3*sw,25),skirt=(4+3*math.sin(t*1.7),2))),rim='ffd080',shade=('2a1040',.45),side=-1 if False else 1)
    cm.put(fr,Y('a6',lambda:lay(lambda c:(palm(c,-W*V(.0,.06),H*1.10,H*V(.92,.66),W*V(.09,.10),'1c0d38','ff7a6a',3),palm(c,W*V(1.03,1.08),H*1.12,H*V(1.02,.72),-W*V(.05,.10),'1c0d38','ff7a6a',5),grass(c,H*V(.99,.965),50,160,4,'1c0d38','120824')))),1.5)
    petals(fr,t,16,('ff8a8a','ffc0a0','ff6f9d'),wind=70,fall=34,size=10); motes(fr,t,18,'ffd890',size=4)
    return fr,e
# ---- 2 / 8 / 14 kitchen
FL=H*V(.84,.86)
def win_geo(): return (W*V(.17,.10),H*V(.10,.12),W*V(.42,.62),H*V(.50,.40))
def room(c,wall,wall2,wood,wood2,night=False):
    x,y,w,h=win_geo(); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-PX,-PY,LW,LH); c.rectangle(x,y,w,h); lin(c,0,0,0,FL,[(0,wall,1),(1,wall2,1)]); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
    for k in range(26): xx=-PX+k*LW/26; c.rectangle(xx,FL-H*.20,2,H*.20); col(c,wood2,.35); c.fill()
    c.rectangle(-PX,FL-H*.205,LW,9); col(c,wood); c.fill()
    c.rectangle(-PX,FL,LW,H); lin(c,0,FL,0,H+PY,[(0,wood,1),(1,wood2,1)]); c.fill()
    for k in range(-9,10): c.move_to(cx+k*W*.075,FL); c.line_to(cx+k*W*.17,H+PY); c.set_line_width(2.5); col(c,wood2,.6); c.stroke()
    for a in ((x-16,y-16,w+32,16),(x-16,y+h,w+32,22),(x-16,y,16,h),(x+w,y,16,h),(x+w/2-6,y,12,h),(x,y+h*.36,w,9)): c.rectangle(*a); col(c,wood); c.fill(); c.rectangle(a[0],a[1],a[2],3); col(c,'ffffff',.18); c.fill()
def curtain(c,x,y,w,h,h1,h2,sg):
    n=7
    for k in range(n): a=x+w*k/n; c.move_to(a,y); c.line_to(a+w/n+2,y); c.curve_to(a+w/n+sg*w*.10,y+h*.5,a+w/n-sg*w*.05,y+h*.8,a+w/n+sg*w*.12,y+h); c.line_to(a+sg*w*.12,y+h); c.curve_to(a-sg*w*.05,y+h*.8,a+sg*w*.10,y+h*.5,a,y); c.close_path(); col(c,h1 if k%2 else h2); c.fill()
def chair(c,x,y,h,wood,dk):
    """dining chair in 3/4 view, y = floor"""
    u=h/100; P=lambda *p:[(x+a*u,y+b*u) for a,b in p]
    for a,b in ((-20,0),(20,0),(-13,-7),(26,-7)): poly(c,P((a-2,b),(a+2,b),(a+2.6,-46),(a-2.6,-46)),dk if b else wood)
    poly(c,P((-25,-45),(23,-45),(31,-53),(-16,-53)),wood); poly(c,P((-25,-45),(23,-45),(23,-40),(-25,-40)),dk)
    for a in (-16,28): poly(c,P((a-2.4,-50),(a+2.4,-50),(a+3.4,-104),(a-1.4,-104)),wood)
    for b in (-100,-86,-72): poly(c,P((-16,b),(30,b),(30,b+6),(-16,b+6)),wood)
def jacket(c,x,y,h,h1,h2,h3,dx=0):
    """jacket hung over a chair back; x,y = same as the chair"""
    u=h/100; Q=lambda a,b:(x+(a+dx)*u,y+b*u)
    smooth(c,[Q(-20,-100),Q(-12,-108),Q(6,-110),Q(26,-108),Q(34,-100),Q(37,-78),Q(35,-52),Q(20,-49),Q(0,-49),Q(-20,-52),Q(-23,-78)]); col(c,h1); c.fill()
    for s,a in ((-1,-19),(1,33)): smooth(c,[Q(a-3,-101),Q(a+3,-102),Q(a+s*6+4,-76),Q(a+s*7+4,-44),Q(a+s*7-4,-42),Q(a+s*5-4,-74)]); col(c,h2); c.fill()
    for a in (-6,8,20): c.move_to(*Q(a,-103)); c.curve_to(*Q(a-2,-88),*Q(a+3,-70),*Q(a,-52)); c.set_line_width(1.5*u); col(c,h2,.8); c.stroke()
    smooth(c,[Q(-9,-111),Q(6,-114),Q(22,-111),Q(17,-104),Q(-4,-104)]); col(c,h3); c.fill(); c.rectangle(*Q(-20,-56),54*u,3.2*u); col(c,h3); c.fill()
def table(c,x,y,w,h,wood,dk,vase=True):
    c.rectangle(x-w/2,y-h,w,h*.09); col(c,wood); c.fill(); c.rectangle(x-w/2,y-h*.91,w,h*.05); col(c,dk); c.fill(); [ (c.rectangle(x+s*w*.42-9,y-h*.88,18,h*.88),col(c,dk),c.fill()) for s in (-1,1)]
    if vase: flowers(c,x-w*.12,y-h,h*.9)
def flowers(c,x,y,h,hs=('ff5f7d','ff8f6d','ff7fae')):
    r=np.random.default_rng(3); smooth(c,[(x-h*.10,y),(x-h*.15,y-h*.16),(x-h*.05,y-h*.33),(x+h*.05,y-h*.33),(x+h*.15,y-h*.16),(x+h*.10,y)]); col(c,'3fb0b8'); c.fill(); c.arc(x-h*.06,y-h*.16,h*.025,0,7); col(c,'d8ffff',.7); c.fill()
    for k in range(7):
        a=-1.57+(k-3)*.27; l=h*(.42+.2*r.random()); X,Y0=x+math.cos(a)*l,y-h*.3+math.sin(a)*l; c.move_to(x,y-h*.3); c.curve_to(x,y-h*.45,X,Y0+h*.1,X,Y0); c.set_line_width(h*.014); col(c,'2f7a58'); c.stroke(); hib(c,X,Y0,h*.10,hs[k%3],k)
def hib(c,x,y,r,h,k=0):
    for i in range(5): a=k+i*1.2566; c.arc(x+math.cos(a)*r*.62,y+math.sin(a)*r*.62,r*.55,0,7); col(c,h if i%2 else mix(h,'ffffff',.14)); c.fill()
    c.arc(x,y,r*.26,0,7); col(c,'a01c46'); c.fill(); c.move_to(x,y); c.line_to(x+r*.6,y-r*.6); c.set_line_width(r*.14); col(c,'ffd35a'); c.stroke()
def wallclock(fr,cm,x,y,r,m,h,face='fff0d0',ring='7a3b4a'):
    X,Y0=cm.pt(x,y,1); dyn(fr,X,Y0,r*2.4,r*2.4,lambda c:(clockface(c,0,0,r,face,ring,'4a2440'),hand(c,h,r*.46,r*.06,'4a2440'),hand(c,m,r*.70,r*.042,'d8345a'),c.arc(0,0,r*.07,0,7),col(c,'4a2440'),c.fill()),z=cm.z)
CK=(W*V(.72,.80),H*V(.22,.60),S*V(.095,.085))
def outside(fr,cm,t,mode):
    if mode=='dusk':
        cm.put(fr,Y('k0',lambda:over(sky([(0,'2a2463'),(.3,'6b3f8e'),(.5,'c25f8d'),(.66,'f08f7e'),(1,'f08f7e')]),cloud(W*.5,H*.36,W*.7,H*.2,4,tones=('4a3a7e','7c4f93','c2728f','f0a896')),lay(lambda c:(dashsea(c,H*V(.50,.44),'8a4f8c','4a3a78',3),palm(c,W*V(.50,.62),H*V(.75,.60),H*V(.55,.36),-60,'241c4a','8a5a9a',4),palm(c,W*V(.24,.20),H*V(.8,.62),H*V(.52,.38),50,'2b2152','8a5a9a',8))))),.3)
def s_kitchen(t):
    fr=base(); e=M.level(t); q=ez((t-10.4)/10); cm=Cam(1.02+.12*q,dx=-30+70*q,fx=W*V(.72,.5),fy=H*V(.55,.7)); outside(fr,cm,t,'dusk'); rain(fr,t,120,a=.45)
    x,y,w,h=win_geo(); TX,CX,CH=W*V(.86,.80),W*V(.68,.46),H*V(.46,.27)
    def rm(c):
        room(c,'3a2f66','5a3f74','7a4560','44264e'); curtain(c,x-w*.10,y-20,w*.17,h*1.08,'c2607e','a84a72',1); curtain(c,x+w*.93,y-20,w*.17,h*1.08,'c2607e','a84a72',-1)
        table(c,TX,FL+H*.05,W*V(.30,.62),H*V(.30,.17),'a35a5c','6b3352'); chair(c,CX,FL+H*.09,CH,'c27a55','8a4a4c'); jacket(c,CX,FL+H*.09,CH,'ffc23d','e39a2c','ffd871')
        for k in range(3): c.arc(TX+W*.03+k*24,FL+H*.05-H*V(.30,.17)-3,7,0,7); col(c,'ff6f86'); c.fill()
    cm.put(fr,Y('k1',lambda:lay(rm)),1); act(fr,cm,1,W*V(.34,.24),FL+H*.05,S*V(.62,.58),lambda c:fig(c,'he',0,0,tilt=6+2*math.sin(t*.8),hands=((-9,-44),(14,-53)),elb=(1,-1)),rim='ff9fb0',shade=('3a2560',.30))
    tt=(t-12)*.16; wallclock(fr,cm,*CK,.5+max(0,ez((t-14.6)/4))*2,.625+ez((t-14.6)/4)*2/12)
    lx,ly=cm.pt(W*V(.80,.62),H*V(.10,.62) if not VERT else H*.10,1); X,Y0=cm.pt(CX,FL-CH*.5,1); glow(fr,X-S*.05,Y0+S*.1,S*.42,'c06a4a',.14+.08*e); motes(fr,t,14,'ffc890',size=4,a=.6); return fr,e
def s_rain(t):
    fr=base(); e=M.level(t); q=t-19.6; cm=Cam(1.14-.09*ez(q/8.5),dx=24*math.sin(q*.3),fy=H*.7); hy=H*V(.56,.60); dy=H*V(.80,.80)
    cm.put(fr,Y('r0',lambda:over(sky([(0,'0b1a44'),(.3,'16386a'),(.5,'2b6a8a'),(.6,'6fae a6'.replace(' ','')),(1,'6faea6')]),cloud(W*.2,H*.30,W*.9,H*.2,41,tones=('122a55','1f4a74','3b7690','7fb3b0')),cloud(W*.8,H*.22,W*.8,H*.2,42,tones=('122a55','1f4a74','3b7690','7fb3b0')))),.1,ox=q*5)
    cm.put(fr,Y('r1',lambda:lay(lambda c:(dashsea(c,hy,'3f8590','143a58',5,'c9fff0'),palm(c,W*V(.10,.06),H*.95,H*V(.72,.52),W*.06,'0c2440','3f8c94',6),palm(c,W*V(.90,.98),H*.98,H*V(.80,.58),-W*.06,'0c2440','3f8c94',9)))),.45)
    rain(fr,t,220,'bfeaf0',.5)
    def deck(c):
        c.rectangle(-PX,dy,LW,H); lin(c,0,dy,0,H+PY,[(0,'4a3f66',1),(1,'241c40',1)]); c.fill()
        for k in range(9): yy=dy+k*k*4+k*9; c.rectangle(-PX,yy,LW,2.5); col(c,'1c1636',.8); c.fill()
        ry=dy-S*.27
        for k in range(int(LW/46)): xx=-PX+k*46; c.rectangle(xx,ry,9,dy-ry); col(c,'c9a7b8' if k%6 else 'e2c2cb'); c.fill(); c.rectangle(xx,ry,3,dy-ry); col(c,'ffffff',.25); c.fill()
        c.rectangle(-PX,ry-10,LW,16); col(c,'e2c2cb'); c.fill(); c.rectangle(-PX,dy-26,LW,10); col(c,'b793aa'); c.fill()
        r=np.random.default_rng(5)
        for bx in (W*V(.20,.10),W*V(.80,.92)):
            bw=S*.40; c.rectangle(bx-bw/2,ry-8,bw,S*.075); col(c,'a5545c'); c.fill()
            for k in range(60): X,Y0=bx+r.uniform(-.5,.5)*bw,ry-r.uniform(-.01,.12)*S; c.save(); c.translate(X,Y0); c.rotate(r.uniform(-1,1)); c.scale(1,.42); c.arc(0,0,S*.028,0,7); c.restore(); col(c,('1f6a5c','2f8a6a','174f52')[k%3]); c.fill()
            for k in range(13): hib(c,bx+r.uniform(-.48,.48)*bw,ry-r.uniform(0,.13)*S,S*r.uniform(.022,.034),('ff4f78','ff7a62','ff86b0')[k%3],k)
        for s in (-1,1): c.rectangle(cx+s*W*V(.44,.47)-13,-PY,26,dy+PY); col(c,'3a2f58'); c.fill()
        c.rectangle(-PX,-PY,LW,PY+H*V(.045,.05)); col(c,'2a2148'); c.fill()
    cm.put(fr,Y('r2',lambda:lay(deck)),1)
    for k in range(V(13,8)):   # string of bulbs
        u=(k+.5)/V(13,8); X,Y0=cm.pt(W*(.06+.88*u),H*V(.05,.055)+S*.09*math.sin(math.pi*u*2%math.pi),1); glow(fr,X,Y0,70,'ffb050',.55+.3*e*math.sin(k*1.7+t*2)**2); cv2.circle(fr,(int(X),int(Y0)),7,(190,235,255),-1,cv2.LINE_AA)
    k=ez((t-24)/2); s=math.sin(t*1.5); act(fr,cm,1,cx,dy+S*.10,S*V(.66,.72),lambda c:fig(c,'she',0,0,lean=2*s,tilt=8*s-6*k,hands=((-16-9*k,-58-14*k+2*s),(16+9*k,-58-16*k-2*s)),elb=(-1,1),hair=(4*s,25),skirt=(4*s,3)),rim='ffd29a',shade=('1c3560',.18))
    X,Y0=cm.pt(cx,dy+S*.10); glow(fr,X,Y0+20,S*.35,'ff9a50',.22); petals(fr,t,30,('ff5f86','ff8f7a','ff9fc0'),wind=95,fall=60,size=12); return fr,e
# ---- 4 every hand points at the door
DX,DB,DWd,DHt=cx,H*V(.80,.84),S*V(.235,.27),S*V(.50,.56)
def _clk():
    r=np.random.default_rng(12); o=[]
    for _ in range(4000):
        R=S*r.choice([.045,.06,.08,.105,.13]); x,y=r.uniform(-60,W+60),r.uniform(-30,DB-S*.12)
        if abs(x-DX)<DWd*.5+R+22 and y>DB-DHt-R-50: continue
        if y+R>DB-S*.08: continue
        if all(math.hypot(x-a,y-b)>R+q+10 for a,b,q,_ in o): o.append((x,y,R,r.integers(99))) if not(x>W-S*.30 and y<S*(.42 if VERT else .24)) else 0
        if len(o)>=V(44,40): break
    return o
CL=_clk()
def s_clocks(t):
    fr=base(); e=M.level(t); q=ez((t-28)/9.6); cm=Cam(1+.17*q,fy=DB-DHt*.4)
    def wall(c):
        c.rectangle(-PX,-PY,LW,LH); lin(c,0,0,0,DB,[(0,'24174f',1),(1,'53296e',1)]); c.fill()
        for k in range(40): c.rectangle(-PX+k*LW/40,-PY,LW/80,DB+PY); col(c,'ffffff',.022); c.fill()
        c.rectangle(-PX,DB,LW,H); lin(c,0,DB,0,H+PY,[(0,'4a2350',1),(1,'1c0f30',1)]); c.fill(); c.rectangle(-PX,DB-S*.05,LW,S*.05); col(c,'6d3a78'); c.fill()
        rs=('ff7a6a','ffb84f','46c2bd','ff6f9d','f2e0c4','8f6fe0')
        for x,y,R,k in CL: c.arc(x+7,y+10,R,0,7); col(c,'120a28',.5); c.fill(); clockface(c,x,y,R,'fff1d6',rs[k%6],'3a1f4a')
        a=DWd/2; c.rectangle(DX-a-20,DB-DHt-20,DWd+40,DHt+20); col(c,'ffcf9a'); c.fill(); c.rectangle(DX-a,DB-DHt,DWd,DHt); lin(c,0,DB-DHt,0,DB,[(0,'fff6cf',1),(1,'ffc06a',1)]); c.fill()
    cm.put(fr,Y('c0',lambda:lay(wall)),1); op=ez((t-31.8)/4.5)
    for x,y,R,k in CL:   # all hands swing round to the door
        X,Y0=cm.pt(x,y); X2,Y2=cm.pt(DX,DB-DHt*.45); g=math.atan2(X2-X,-(Y2-Y0))/6.2832; k2=ez((t-28.6-(k%7)*.18)/3.4); w=(1-k2)*(2+k%3)*(1 if k%2 else -1); z=cm.z
        for ln,wd,hh,ex in ((.44,.05,'3a1f4a',.18*(1-k2)),(.70,.034,'e0335f',0)):
            a=(g+w+ex)*6.2832; d=(math.sin(a),-math.cos(a)); cv2.line(fr,(int((X-d[0]*R*z*.14)*16),int((Y0-d[1]*R*z*.14)*16)),(int((X+d[0]*R*z*ln)*16),int((Y0+d[1]*R*z*ln)*16)),bgr(hh),max(2,int(R*wd*2)),cv2.LINE_AA,4)
        cv2.circle(fr,(int(X),int(Y0)),max(3,int(R*.07)),bgr('3a1f4a'),-1,cv2.LINE_AA)
    # door swinging open
    X0,Yb=cm.pt(DX-DWd/2,DB); X1,Yt=cm.pt(DX+DWd/2,DB-DHt); w=(X1-X0)*(1-.80*op); sk=(Yb-Yt)*.055*op
    if op>.01: addpoly(fr,[(X0+w,Yb),(X1,Yb),(X1+S*.35*op,H),(X0+w-S*.45*op,H)],'ffb45a',.55*op+.15*e,7)
    P=lambda u,v:(X0+w*u,Yt-sk*u+(Yb-Yt+2*sk*u)*v)
    fp=lambda pts,h:cv2.fillPoly(fr,[np.int32([(a*16,b*16) for a,b in pts])],bgr(h),cv2.LINE_AA,4)
    fp([P(0,0),P(1,0),P(1,1),P(0,1)],'2f9a9c'); [fp([P(.14,a),P(.86,a),P(.86,b),P(.14,b)],'237b82') for a,b in ((.08,.46),(.55,.92))]; a=P(.86,.51); cv2.circle(fr,(int(a[0]),int(a[1])),8,bgr('ffd36a'),-1,cv2.LINE_AA)
    X,Y0=cm.pt(DX,DB-DHt*.5); glow(fr,X+w*.4,Y0,S*.5,'ffb050',.25+.45*op); act(fr,cm,1.15,cx-S*V(.30,.18),H*V(1.02,.985),S*V(.62,.66),lambda c:fig(c,'he',0,0,lean=2,tilt=4+2*math.sin(t),hands=((-13,-47),(14,-49))),rim='ffc070',shade=('24123f',.5)); motes(fr,t,22,'ffd890',size=4); return fr,e
# ---- 5 scooter on the coast road
def s_ride(t):
    fr=base(); e=M.level(t); kk=M.kick(t); q=t-37.6; cm=Cam(1.03+.05*math.sin(q*.35)+.006*kk,dy=5*math.sin(q*1.3),fy=H*.7); hy=H*V(.56,.60); rd=H*V(.80,.80)
    cm.put(fr,Y('d0',lambda:sky([(0,'1d2f8a'),(.18,'5a3fae'),(.36,'d9559c'),(.5,'ff8a70'),(.6,'ffd07a'),(1,'ffd07a')])),.05)
    sx,sy=cm.pt(W*V(.72,.60),hy-S*.10,.1); glow(fr,sx,sy,S*.62,'ffb060',.6+.2*e); cv2.circle(fr,(int(sx*16),int(sy*16)),int(S*.13*16),bgr('fff0b0'),-1,cv2.LINE_AA,4)
    cm.put(fr,Y('d1',lambda:over(cloud(W*.30,hy+8,W*.9,H*.24,51,tones=('8a3f9e','d2549a','ff8f86','ffe2ac')),cloud(W*1.0,hy+6,W*.6,H*.17,52,tones=('8a3f9e','d2549a','ff8f86','ffe2ac')))),.15,ox=-q*9)
    cm.put(fr,Y('d2',lambda:lay(lambda c:(ridge(c,hy-26,20,'8a4aa0',6,h2='6a3a90'),dashsea(c,hy,'f0787e','4a2a80',7,'ffe0b0',200)))),.3,ox=-q*4); glitter(fr,t,sx,hy,rd,S*.12,S*.3,'ffe6a0',90,.8)
    def road(c):
        c.rectangle(-PX,rd-S*.02,LW,H); lin(c,0,rd,0,H+PY,[(0,'5a3a86',1),(1,'2a1a52',1)]); c.fill(); c.rectangle(-PX,rd-S*.03,LW,S*.03); col(c,'ffc7a0'); c.fill()
    pl=[Y('dp%d'%k,lambda k=k:patch(S*.95,S*1.05,lambda c:palm(c,S*.47,S*1.04,S*(.72+.10*k),S*(.05-.05*k),'3a1c5c','ff7a7a',20+k))) for k in range(3)]
    sp=S*.62; n=W/S*2+3; per=S*.78
    for k in range(int(n)+2):
        X=(k*per-(q*sp)%(per*3))-S*.95; paste(fr,pl[k%3],X,rd-S*1.03-cm.dy)
    cm.put(fr,Y('d3',lambda:lay(road)),1)
    for k in range(-1,int(W/(S*.16))+2):   # rail posts and road dashes
        X=k*S*.16-(q*sp*1.25)%(S*.16); cv2.rectangle(fr,(int(X),int(rd-S*.10)),(int(X+9),int(rd-S*.01)),bgr('ffd9b4'),-1)
    cv2.rectangle(fr,(0,int(rd-S*.105)),(W,int(rd-S*.088)),bgr('ffe6c8'),-1)
    for k in range(-1,int(W/(S*.45))+2):
        X=k*S*.45-(q*sp*1.9)%(S*.45); cv2.fillPoly(fr,[np.int32([(X,rd+S*.135),(X+S*.22,rd+S*.135),(X+S*.20,rd+S*.152),(X-S*.02,rd+S*.152)])],bgr('ffd890'),cv2.LINE_AA)
    b=1.2*math.sin(t*9)*.6; hs=math.sin(t*6)
    def g(c):
        c.save(); c.scale(1,.13); rad(c,0,0,46,'10082a',.9); c.restore(); c.translate(0,b); c.rotate(-.015+.01*math.sin(t*2))
        w=ez((t-42)/1); fig(c,'she',-18,1,hip=(0,-36),lean=6,tilt=-6-6*w,hands=((12,-58),(13-30*w*0,-56)) if w<.02 else ((12,-58),(13*(1-w)-10*w,-56*(1-w)-98*w+2*hs)),elb=(-1,-1 if w<.5 else 1),knee=(-1,-1),feet=((16,-14),(17,-14)),hair=(-24,3+5*hs),skirt=(1,-3))
        fig(c,'he',-6,1,hip=(0,-36),lean=9,tilt=2,hands=((24,-56),(25,-56)),elb=(-1,-1),knee=(-1,-1),feet=((17,-14),(19,-14))); scooter(c,q*14)
    act(fr,cm,1,cx-S*.04+S*.05*math.sin(q*.5),rd+S*.085,S*V(.60,.66),g,rim='ffd890',side=1,shade=('4a2070',.14)); X,Y0=cm.pt(cx+S*.16,rd-S*.18); glow(fr,X+S*.05,Y0,S*.2,'fff0b0',.35)
    petals(fr,t,18,('ffd0a0','ff8fa0','ffb0c8'),wind=-620,fall=30,size=9); return fr,e
# ---- 6 beach dance
def s_beach(t):
    fr=base(); e=M.level(t); kk=M.kick(t); q=t-47; cm=Cam(1.0+.12*ez(q/10)+.008*kk,dx=26*math.sin(q*.3),fy=H*.7); hy=H*V(.52,.56); gy=H*V(.80,.83)
    cm.put(fr,Y('b0',lambda:over(sky([(0,'0d1350'),(.25,'33268a'),(.42,'8a3f9e'),(.53,'f06a8a'),(1,'f06a8a')]),cloud(W*.75,hy+8,W*.8,H*.16,61,tones=('3a2a80','6a3a94','b85a9c','ff9a9a')),cloud(W*.1,hy+8,W*.5,H*.12,62,tones=('3a2a80','6a3a94','b85a9c','ff9a9a')))),.08); cm.put(fr,Y('b1',lambda:cv2.convertScaleAbs(stars(380,14,.4,milky=False),alpha=.9)),.05)
    cm.put(fr,Y('b2',lambda:lay(lambda c:(dashsea(c,hy,'a04a98','2a2470',9,'ffb0c0',170),palm(c,W*V(.06,.02),gy+30,H*V(.74,.50),W*.05,'1a1240','b0509a',11),palm(c,W*V(.95,.99),gy+30,H*V(.80,.55),-W*.05,'1a1240','b0509a',12),smooth(c,[(-PX,gy-S*.10),(W*.3,gy-S*.14),(W*.7,gy-S*.12),(W+PX,gy-S*.09),(W+PX,H+PY),(-PX,H+PY)]),lin(c,0,gy-S*.14,0,H,[(0,'d07a86',1),(.3,'a8587e',1),(1,'4a2660',1)]),c.fill()))),.6)
    # strings of lights
    for j,(x0,x1,y0,sag) in enumerate(((-.05,.55,V(.16,.12),.13),(.45,1.05,V(.14,.10),.14),(.1,.95,V(.08,.06),.16))):
        n=V(16,9); pp=[cm.pt(W*(x0+(x1-x0)*k/n),H*y0+S*sag*4*(k/n)*(1-k/n),.7) for k in range(n+1)]; cv2.polylines(fr,[np.int32(pp)],False,bgr('1a1240'),3,cv2.LINE_AA)
        for k,(X,Y0) in enumerate(pp): on=.5+.5*math.sin(beat(t)*math.pi+k*math.pi); hh=('ffc45a','ff7a8a','5ae0d8')[(k+j)%3]; glow(fr,X,Y0+9,60,hh,.4+.6*on*(.4+.6*e)); cv2.circle(fr,(int(X),int(Y0+9)),7,bgr(mix(hh,'ffffff',.6)),-1,cv2.LINE_AA)
    b=beat(t); r=np.random.default_rng(6)
    for k,(u,d) in enumerate(V(((.08,0),(.15,.02),(.235,0),(.31,.015),(.69,.01),(.765,0),(.85,.02),(.93,0)),((.06,0),(.20,.02),(.80,.01),(.94,0)))):
        s=math.sin(math.pi*(b+.13*k)); up=k%3!=0; who='he' if k%2 else 'she'; pal={'top':('3a2470','2c2a80','4a2478')[k%3],'top2':'2a1a5c','leg':'241a52','leg2':'1c1444','skin':'5a3060','hair':'160e34'}; act(fr,cm,.8,W*u,gy-S*.065+H*d,S*V(.27,.26),lambda c:fig(c,who,0,0,hip=(1.5*s,-46-abs(s)*2),lean=3*s,hands=((-14,-109+4*s),(15,-106-5*s)) if up else ((-15,-52),(16,-60+6*s)),elb=(-1,1) if up else (1,-1),hair=(3*s,24),pal=pal),rim='ff8fa0',side=1 if u<.5 else -1)
    fx,fy=cm.pt(W*V(.36,.20),gy-S*.02,.9)  # fire
    for k in range(4): glow(fr,fx,fy-S*.03,S*(.45-.1*k),'ff7a30',.18+.10*math.sin(t*11+k)+.1*e)
    def fire(c):
        for h,ws,hh in (('ff6a2a',1,1),('ffb03a',.66,.74),('fff0a0',.36,.45)):
            F=lambda a,b:(a*ws*S*.05+math.sin(t*9+b*3)*S*.006*b,-b*hh*S*.15*(1+.12*math.sin(t*13+hh*5))); smooth(c,[F(-1,0),F(-1.1,.3),F(-.4,.65),F(0,1.15),F(.35,.7),F(1.1,.35),F(1,0),F(0,-.1)]); col(c,h); c.fill()
        for a in (-1,1): tap(c,(-a*S*.055,S*.012),(a*S*.05,-S*.012),S*.010,S*.010,'3a1a30')
    dyn(fr,fx,fy,S*.4,S*.5,fire,z=1); X,Y0=cm.pt(cx,gy+S*.055); 
    act(fr,cm,1,cx+S*V(.03,.03),gy+S*.075,S*V(.58,.64),lambda c:(c.save(),c.scale(1,.13),rad(c,0,0,34,'2a0f3a',.8),c.restore(),dance(c,b)),rim='ffb060',side=-1,shade=('3a1a60',.10)); motes(fr,t,34,'ffb050',size=4,rise=60,a=1,y0=.2,y1=.85); return fr,e
# ---- 7 the atoll is a clock, the boat is the hand
def s_atoll(t):
    fr=base(); e=M.level(t); q=t-57.4; D=int(math.hypot(W,H)*1.12); R=S*.36
    def sea():
        r=np.random.default_rng(9); f=sum(cv2.resize(r.random((max(3,D//s),max(3,D//s))).astype(np.float32),(D,D),interpolation=cv2.INTER_CUBIC)*w for s,w in ((300,.5),(120,.3),(46,.2))); yy,xx=np.mgrid[0:D,0:D]-D/2; rr=np.hypot(xx,yy); sh=np.exp(-((rr-R)/(S*.115))**2)+.55*np.exp(-(rr/(R*.9))**4)
        d=np.clip(sh*1.0+(f-.5)*.55,0,1)[...,None]; A,B,Cc,Dd=[np.array(bgr(h),np.float32) for h in ('0b5a9c','14a0b8','5fe0cf','c8fbe4')]; im=A+(B-A)*np.clip(d*3,0,1); im=im+(Cc-im)*np.clip(d*3-1,0,1); im=im+(Dd-im)*np.clip(d*3-2.1,0,1)
        g=np.abs(cv2.resize(r.normal(0,1,(D//26,D//26)).astype(np.float32),(D,D),interpolation=cv2.INTER_CUBIC)); im+=np.where(g<.05,1,0)[...,None]*cv2.GaussianBlur((g<.05).astype(np.float32),(0,0),1)[...,None]*16
        a=np.dstack([np.clip(im,0,255),np.full((D,D),255)]).astype(np.uint8)
        def isl(c):
            c.translate(D/2,D/2); rs=np.random.default_rng(4)
            for hh,w,o in (('fff6d8',S*.080,0),('ffdca0',S*.062,0),('6dbb6a',S*.034,0),('3f9a62',S*.022,0)):
                pts=[(math.cos(k/90*6.2832)*(R+S*.008*math.sin(k*.7)+S*.005*math.sin(k*1.9)),math.sin(k/90*6.2832)*(R+S*.008*math.sin(k*.7)+S*.005*math.sin(k*1.9))) for k in range(90)]; c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_line_width(w); col(c,hh); c.stroke()
            for k in range(12):
                a=k/12*6.2832; big=k%3==0; rr=S*(.066 if big else .046); x,y=math.sin(a)*R,-math.cos(a)*R
                for dx,al in ((S*.014,.35),(0,1)):
                    for j in range(11): b=j/11*6.2832+k; tap(c,(x+dx,y+dx),(x+dx+math.cos(b)*rr,y+dx+math.sin(b)*rr),S*.007,S*.0015,'0d4a4a' if dx else ('1f7f58' if j%2 else '49b36a'))
                c.arc(x,y,S*.008,0,7); col(c,'8a5a3a'); c.fill()
        return comp(a,patch(D,D,isl))
    im=Y('at',sea); z=1.16-.16*ez(q/9); ang=-9+14*ez(q/10); m=cv2.getRotationMatrix2D((D/2,D/2),ang,z); m[0,2]+=W/2-D/2; m[1,2]+=H*V(.47,.62)-D/2; fr[:]=cv2.warpAffine(im,m,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)[...,:3]
    ox,oy=W/2,H*V(.47,.62); a=ang/360; 
    def f(c):
        c.scale(z,z); c.rotate(-math.radians(ang)); hand(c,.62,R*.42,S*.011,'fff6d8',tail=.0); h2=spinhand(t,57.4,65.5,1.5,.5); q0=h2*6.2832
        n=34   # wake
        for k in range(n):
            b=q0-k*.035*min(1,(65.9-t)/1.5+.1); l=R*.66; c.arc(math.sin(b)*l,-math.cos(b)*l,S*(.004+.0011*k),0,7); col(c,'ffffff',.42*(1-k/n)); c.fill()
        c.rotate(q0); [ (tap(c,(0,-R*.10),(0,-R*.60),S*.003,S*.004,'ffffff')) for _ in (0,)]
        c.translate(0,-R*.66); u=S*.0022; c.scale(u,u)
        c.rotate(math.pi/2); smooth(c,[(-24,-11),(6,-12),(26,-5),(34,0),(26,5),(6,12),(-24,11),(-27,0)]); col(c,'ff5a5f'); c.fill(); smooth(c,[(-20,-8),(5,-8.5),(24,0),(5,8.5),(-20,8)]); col(c,'ffe8c4'); c.fill()
        for x,h,s in ((-8,'f1e3cc','2a1a22'),(8,'ff8a6a','3b1c24')): c.save(); c.translate(x,0); c.scale(.62,1); c.arc(0,0,6.6,0,7); c.restore(); col(c,h); c.fill(); c.arc(x,0,3.6,0,7); col(c,s); c.fill()
        c.arc(0,0,0.1,0,7)
    dyn(fr,ox,oy,R*2.5,R*2.5,f); r=np.random.default_rng(2)
    for k in range(70):
        X,Y0=r.random()*W,r.random()*H; b=math.sin(t*r.uniform(1,2.6)+k); 
        if b>.55: glow(fr,X,Y0,int(16+18*r.random()),'ffffff',(b-.55)*1.6)
    cl=Y('atc',lambda:cloud(cx,H*.5,W*.6,H*.30,71,tones=('b8d8ec','dcecf6','ffffff','ffffff'))); sh=Y('ats',lambda:silhouette(cl,'063a66')); cm=Cam(1.5); cm.put(fr,sh,1,.28,ox=-W*.62+q*46+60); cm.put(fr,cl,1,.9,ox=-W*.70+q*52); return fr,e
# ---- 8 burnt toast, a whole weekend through one window
def s_toast(t):
    fr=base(); e=M.level(t); k2=ez((t-76.2)/1.6); cm=Cam(1.02+.05*ez((t-67)/8)+.34*k2,fx=W*V(.42,.5),fy=H*V(.75,.62)); u=ez((t-73)/11.5); x,y,w,h=win_geo()
    A=Y('t0',lambda:over(sky([(0,'5ab8ea'),(.3,'a8e2ea'),(.5,'ffeccb'),(1,'ffeccb')]),cloud(W*.25,H*.44,W*.6,H*.2,81,tones=('8ab8d8','c4e2ee','fff6e6','ffffff'))))
    B=Y('t1',lambda:over(sky([(0,'4a2f96'),(.25,'c44a94'),(.42,'ff7d6a'),(.52,'ffc870'),(1,'ffc870')]),cloud(W*.25,H*.44,W*.6,H*.2,81,tones=('8a3f9e','d2549a','ff8f86','ffe2ac'))))
    cm.put(fr,A,.1); 
    if u>0: g=base(); cm.put(g,B,.1); fr=cv2.addWeighted(fr,1-u,g,u,0)
    an=math.pi*(.98-.96*ez((t-67)/18)) if False else math.pi*(.85-.75*u); sx,sy=cm.pt(x+w*.5+math.cos(an)*w*.46,y+h*.78-math.sin(an)*h*.62,.2); glow(fr,sx,sy,S*.5,mix('fff0b0','ff9a50',u),.6); cv2.circle(fr,(int(sx),int(sy)),int(S*.055),bgr(mix('fffbe0','ffe08a',u)),-1,cv2.LINE_AA)
    cm.put(fr,Y('t2',lambda:lay(lambda c:(dashsea(c,H*V(.50,.45),'3fc0c8','2a8ab0',3,'ffffff'),palm(c,W*V(.52,.66),H*V(.8,.62),H*V(.58,.38),-60,'1f6a5c','7fd08a',4),palm(c,W*V(.22,.16),H*V(.85,.66),H*V(.50,.36),50,'1f6a5c','7fd08a',8)))),.3)
    def rm(c): room(c,'ffd9a0','ffb98a','e08a62','b05a52'); curtain(c,x-w*.10,y-20,w*.16,h*1.08,'fff6e4','ffe2c4',1); curtain(c,x+w*.94,y-20,w*.16,h*1.08,'fff6e4','ffe2c4',-1); [ (c.rectangle(W*V(.66,.0),H*V(a,b),W*V(.30,.0),12),col(c,'c2704f'),c.fill()) for a,b in ((.44,.5),(.30,.5))]; [ (c.arc(W*(.69+.05*k),H*.44-S*.028,S*.028,0,7),col(c,('ff7a6a','3fb0b8','ffc23d','ff8fb0')[k%4]),c.fill()) for k in range(6) if not VERT]
    cm.put(fr,Y('t3',lambda:lay(rm)),1)
    if not VERT: wallclock(fr,cm,W*.765,H*.165,S*.075,.5+u*8,.625+u*8/12,ring='3fb0b8')
    b=beat(t); s=math.sin(math.pi*b); s2=math.sin(math.pi*b/2); px=W*V(.40,.46); c0=k2
    if k2<.5:   # she dances alone, he watches
        act(fr,cm,1,px,FL+H*.045,S*V(.60,.58),lambda c:(c.save(),c.scale(1,.13),rad(c,0,0,20,'7a3040',.5),c.restore(),fig(c,'she',0,0,hip=(2.5*s2,-45-abs(s)*1.8),lean=-4*s2,tilt=7*s2,hands=((-15-3*s2,-104+5*s),(16-3*s2,-101-6*s)),elb=(-1,1),feet=((-5,-1.5-max(0,s)*4),(5,-1.5-max(0,-s)*4)),hair=(-7*s2,24),skirt=(6*s2,4+2*abs(s)))),rim='fff0c0')
        act(fr,cm,1,W*V(.68,.82),FL+H*.05,S*V(.62,.60),lambda c:fig(c,'he',0,-1,hip=(0,-48.6-abs(s)*.4),lean=2,tilt=3*s,hands=((-11,-58),(9,-46)),elb=(1,1),knee=(1,1),feet=((-4,-1.5),(4,-1.5))),rim='fff0c0',side=-1)
    else: act(fr,cm,1,px,FL+H*.045,S*V(.60,.58),lambda c:(c.save(),c.scale(1,.13),rad(c,0,0,30,'7a3040',.5),c.restore(),dance(c,b,turn=False)),rim='fff0c0',shade=('d0486a',.16*u))
    def ctr(c):
        yy=H*V(.825,.875); c.rectangle(-PX,yy,LW,H); lin(c,0,yy,0,H+PY,[(0,'3f9aa0',1),(1,'1f5a70',1)]); c.fill(); c.rectangle(-PX,yy-14,LW,26); col(c,'fff0d8'); c.fill(); c.rectangle(-PX,yy+10,LW,5); col(c,'000000',.2); c.fill(); X=W*V(.80,.70); u_=S*.26
        poly(c,[(X-u_*.45,yy-14),(X-u_*.42,yy-u_*.55),(X+u_*.42,yy-u_*.55),(X+u_*.45,yy-14)],'ff6a5e'); smooth(c,[(X-u_*.46,yy-14),(X-u_*.47,yy-u_*.52),(X-u_*.36,yy-u_*.63),(X+u_*.36,yy-u_*.63),(X+u_*.47,yy-u_*.52),(X+u_*.46,yy-14)]); col(c,'ff6a5e'); c.fill(); c.move_to(X-u_*.34,yy-u_*.5); c.line_to(X+u_*.1,yy-u_*.5); c.set_line_width(7); col(c,'ffc4b0'); c.stroke(); c.rectangle(X-u_*.33,yy-u_*.63,u_*.66,8); col(c,'5a1f30'); c.fill(); c.rectangle(X+u_*.46,yy-u_*.38,u_*.09,12); col(c,'5a1f30'); c.fill()
    X,yy=W*V(.80,.70),H*V(.825,.875); u_=S*.26; pop=0
    for t0 in (70.0,72.4): v=(t-t0); pop=max(pop,(1-((v-.35)/.35)**2)*S*.16 if 0<v<.7 else 0)
    up=S*.07+pop; X1,Y1=cm.pt(X,yy-u_*.6-up,1.2)
    def tst(c):
        for a,o in ((-.13,-S*.004),(.13,S*.004)): c.save(); c.translate(a*u_,o); c.rotate(a*.3*(pop/(S*.16)+.2)); smooth(c,[(-u_*.12,u_*.40),(-u_*.13,-u_*.02),(-u_*.15,-u_*.12),(0,-u_*.17),(u_*.15,-u_*.12),(u_*.13,-u_*.02),(u_*.12,u_*.40)]); col(c,'5a2f22'); c.fill_preserve(); c.set_line_width(5); col(c,'2f1814'); c.stroke(); c.restore()
    if k2<.98: dyn(fr,X1,Y1,u_*1.4,u_*1.6,tst,a=1)
    cm.put(fr,Y('t4',lambda:lay(ctr)),1.2)
    if k2<.98 and t>70:   # smoke
        for k in range(9): v=((t*.35+k/9)%1); rr=int(S*(.035+.075*v)); paste(fr,Y('sm%d'%(rr//4),lambda rr=rr:patch(rr*2,rr*2,lambda c:rad(c,rr,rr,rr,'6a5a6c',.85))),X1+S*.06*math.sin(v*6+k*.4+t)*v-rr,Y1-S*.12-v*S*.42-rr,.42*math.sin(math.pi*min(1,v+.15))*ez((t-70)/1))
    motes(fr,t,22,'fff0c0',size=4,a=.7); return fr,e
# ---- 9 the lighthouse beam finds his door
def s_light(t):
    fr=base(); e=M.level(t); q=t-85.2; cm=Cam(1.0+.08*ez(q/10),dx=-18+30*ez(q/10),fy=H*.6); hy=H*V(.60,.62)
    LX,LYy,LT=W*V(.74,.70),H*V(.72,.74),H*V(.50,.36); hx_,hyy=W*V(.27,.24),H*V(.665,.755); top=(LX,LYy-LT)
    cm.put(fr,Y('l0',lambda:over(sky([(0,'070d38'),(.3,'14246e'),(.5,'3a3f9a'),(.62,'8a5ab0'),(1,'8a5ab0')]),cloud(W*.45,hy+6,W*.9,H*.16,91,tones=('1c2a6a','34429a','6a66b8','c49ad8')))),.08); cm.put(fr,Y('l1',lambda:stars(620,15,.6)),.05)
    cm.put(fr,Y('l2',lambda:lay(lambda c:dashsea(c,hy,'4a4aa0','0e1548',11,'c0b0ff',200))),.4); bx,by=cm.pt(*top); X2,Y2=cm.pt(hx_,hyy-S*.05); tgt=math.atan2(X2-bx,-(Y2-by))/6.2832; ang=tgt+(1-ez((t-86)/6.2))*1.55; land=ez((t-91.6)/.8)
    def isl(c):
        smooth(c,[(-PX*1.5,H*V(.74,.80)),(W*.12,hyy+4),(hx_,hyy-2),(W*V(.40,.42),hyy+S*.03),(W*.55,H*V(.80,.83)),(LX-S*.2,LYy+8),(LX,LYy-6),(LX+S*.22,LYy+10),(W+PX*1.5,H*V(.80,.82)),(W+PX,H*1.4),(-PX,H*1.4)]); lin(c,0,hyy,0,H,[(0,'2a2a6a',1),(1,'0c0e34',1)]); c.fill()
        r=np.random.default_rng(3)
        for k in range(9):
            X=W*V(.06+.045*k,.04+.06*k); 
            if abs(X-hx_)<S*.09: continue
            yb=hyy+S*(.02+.03*r.random()); w=S*r.uniform(.05,.07); hh=S*r.uniform(.05,.08); c.rectangle(X-w/2,yb-hh,w,hh+S*.03); col(c,('3a3f86','443a80','2f3a78')[k%3]); c.fill(); poly(c,[(X-w*.62,yb-hh),(X,yb-hh-w*.5),(X+w*.62,yb-hh)],'5a3f86'); c.rectangle(X-w*.18,yb-hh*.7,w*.3,hh*.35); col(c,'ffc46a',.85 if k%2 else .25); c.fill()
        w,hh=S*.12,S*.10; c.rectangle(hx_-w/2,hyy-hh,w,hh+S*.02); col(c,'f2d8c8'); c.fill(); poly(c,[(hx_-w*.64,hyy-hh),(hx_,hyy-hh-w*.55),(hx_+w*.64,hyy-hh)],'ff6a5e'); c.rectangle(hx_-w*.13,hyy-hh*.74,w*.26,hh*.76); col(c,'2f9a9c'); c.fill(); c.rectangle(hx_+w*.22,hyy-hh*.7,w*.18,hh*.3); col(c,'ffd27a'); c.fill()
        palm(c,hx_-S*.12,hyy+20,S*.30,-S*.03,'14184a','5a5ab8',5); palm(c,W*V(.92,.96),LYy+30,S*.36,S*.03,'14184a','5a5ab8',7)
        n=7; w0,w1=S*.058,S*.036
        for k in range(n): a,b=k/n,(k+1)/n; wa,wb=w0+(w1-w0)*a,w0+(w1-w0)*b; poly(c,[(LX-wa,LYy-LT*.94*a),(LX+wa,LYy-LT*.94*a),(LX+wb,LYy-LT*.94*b),(LX-wb,LYy-LT*.94*b)],'ff6a6e' if k%2 else 'f6e2dc'); poly(c,[(LX+wa*.35,LYy-LT*.94*a),(LX+wa,LYy-LT*.94*a),(LX+wb,LYy-LT*.94*b),(LX+wb*.35,LYy-LT*.94*b)],'3a2a70',.35)
        c.rectangle(LX-S*.05,LYy-LT*.955,S*.10,S*.012); col(c,'2a2458'); c.fill()
    cm.put(fr,Y('l3',lambda:lay(isl)),1)
    d=(math.sin(ang*6.2832),-math.cos(ang*6.2832)); far=S*2.2*(1-land)+land*math.hypot(X2-bx,Y2-by)*1.0; p=(-d[1],d[0]); w2=far*.075
    addpoly(fr,[(bx+p[0]*8,by+p[1]*8),(bx+d[0]*far+p[0]*w2,by+d[1]*far+p[1]*w2),(bx+d[0]*far-p[0]*w2,by+d[1]*far-p[1]*w2),(bx-p[0]*8,by-p[1]*8)],'ffb860',.34+.10*e,4)
    R=S*.082
    def f(c): clockface(c,0,0,R,'fff0c4','2a2458','4a2a60'); hand(c,ang-.33,R*.44,R*.06,'4a2a60'); hand(c,ang,R*.80,R*.045,'e0335f'); c.arc(0,0,R*.07,0,7); col(c,'4a2a60'); c.fill()
    glow(fr,bx,by,int(S*.26),'ffd890',.8+.2*e); dyn(fr,bx,by,R*2.4,R*2.4,f,z=cm.z); X,Y0=cm.pt(hx_,hyy-S*.04); glow(fr,X,Y0,int(S*.26),'ff9a40',.12+.38*land)
    glitter(fr,t,X2+S*.1,cm.pt(0,H*V(.82,.86))[1],H,S*.1,S*.4,'ffd890',30,.35)
    act(fr,cm,1,hx_+S*.115,hyy+S*.030,S*.115,lambda c:fig(c,'she',0,-1,hands=((-12,-60),(8,-45)),elb=(1,1),knee=(1,1),hair=(6+2*math.sin(t*2),22),skirt=(3,2)),rim='ffd890',side=-1); motes(fr,t,20,'c8d0ff',size=3,a=.6,y0=.1,y1=.7); return fr,e
# ---- 10 ferris wheel clock
FX,FY,FR_=cx,H*V(.45,.40),S*V(.36,.41)
def s_wheel(t):
    fr=base(); e=M.level(t); kk=M.kick(t); q=t-94.8; cm=Cam(1.14-.12*ez(q/9)+.006*kk,fy=H*V(.7,.62),dy=-14+14*ez(q/9)); gy=H*V(.80,.80)
    cm.put(fr,Y('f0',lambda:over(sky([(0,'0a0a3c'),(.3,'2a1a78'),(.55,'8a2f9a'),(.75,'ff5f8a'),(1,'ff8a7a')]),cloud(W*.85,H*.70,W*.7,H*.22,96,tones=('3a1f80','7a2f94','d0509a','ff9aa0')),cloud(W*.08,H*.72,W*.6,H*.18,97,tones=('3a1f80','7a2f94','d0509a','ff9aa0')))),.08); cm.put(fr,Y('f1',lambda:cv2.convertScaleAbs(stars(420,16,.6,milky=False),alpha=.9)),.05)
    def fair(c):
        c.rectangle(-PX,gy,LW,H); lin(c,0,gy,0,H+PY,[(0,'5a2a86',1),(1,'180c40',1)]); c.fill()
        for k in range(8): yy=gy+k*k*4+k*8; c.rectangle(-PX,yy,LW,2.4); col(c,'14093a',.6); c.fill()
        for s in (-1,1): tap(c,(FX+s*FR_*.62,gy+4),(FX,FY),S*.014,S*.011,'2a1660')
        for k,(u,hh) in enumerate(V(((.02,'ff6a6e'),(.13,'46c2bd'),(.24,'ffb84f'),(.78,'ff6f9d'),(.89,'46c2bd'),(1.0,'ffb84f')),((-.02,'ff6a6e'),(.17,'46c2bd'),(.85,'ffb84f'),(1.03,'ff6f9d')))):
            X=W*u; w=S*.17; h=S*.17; c.rectangle(X-w/2,gy-h,w,h+4); col(c,'2a1660'); c.fill(); c.rectangle(X-w*.42,gy-h*.80,w*.84,h*.42); lin(c,0,gy-h*.8,0,gy-h*.38,[(0,'fff0b0',1),(1,'ff9a5a',1)]); c.fill()
            for j in range(6): a=X-w*.6+j*w*.2; poly(c,[(a,gy-h*.82),(a+w*.2,gy-h*.82),(a+w*.17+(X-a)*.05,gy-h*1.22),(a+w*.03+(X-a)*.05,gy-h*1.22)],hh if j%2 else 'fff0dc'); c.arc(a+w*.1,gy-h*.82,w*.1,0,3.15); col(c,hh if j%2 else 'fff0dc'); c.fill()
    cm.put(fr,Y('f2',lambda:lay(fair)),.9); x,y=cm.pt(FX,FY,.9); z=1+(cm.z-1)*.9; R=FR_*z; b=beat(t); rot=q*.045
    mh=spinhand(t,95,101.6,3,.5); hh_=.625-(.5-mh)/12
    def wheel(c):
        for r_,w in ((1,7),(.90,4),(.34,4)): c.arc(0,0,R*r_,0,7); c.set_line_width(w); col(c,'ff9ac0' if r_==1 else 'b86ad8'); c.stroke()
        for k in range(24): a=k/24*6.2832+rot; c.move_to(math.sin(a)*R*.34,-math.cos(a)*R*.34); c.line_to(math.sin(a)*R,-math.cos(a)*R); c.set_line_width(2.4); col(c,'c88af0',.75); c.stroke()
        for k in range(12):
            a=k/12*6.2832+rot; X,Yy=math.sin(a)*R,-math.cos(a)*R; r_=S*.034; c.move_to(X-r_,Yy+r_*.9); c.curve_to(X-r_*1.1,Yy+r_*2.3,X+r_*1.1,Yy+r_*2.3,X+r_,Yy+r_*.9); c.close_path(); col(c,('ff6a6e','ffb84f','46c2bd','ff6f9d')[k%4]); c.fill(); c.arc(X,Yy+r_*.45,r_*1.15,3.14,6.2832); c.close_path(); col(c,'fff0dc'); c.fill(); c.move_to(X-r_*.8,Yy+r_*.9); c.line_to(X-r_*.8,Yy+r_*.3); c.move_to(X+r_*.8,Yy+r_*.9); c.line_to(X+r_*.8,Yy+r_*.3); c.set_line_width(3); col(c,'fff0dc'); c.stroke()
        c.save(); c.arc(0,0,R*.335,0,7); col(c,'2a1050',.75); c.fill(); c.restore()
        hand(c,hh_,R*.52,R*.040,'ffe9a8',.10); hand(c,mh,R*.86,R*.030,'ffffff',.10); c.arc(0,0,R*.075,0,7); col(c,'ff5a7a'); c.fill(); c.arc(0,0,R*.04,0,7); col(c,'fff0dc'); c.fill()
    glow(fr,x,y,int(R*1.5),'ff4f9a',.28+.22*e); dyn(fr,x,y,R*2.6,R*2.6,wheel)
    for k in range(48):
        a=k/48*6.2832+rot; on=((k+int(b*2))%4==0); X,Yy=x+math.sin(a)*R,y-math.cos(a)*R; h=('ffd060','ff7ab0','70f0e0')[k%3]; glow(fr,X,Yy,34 if on else 22,h,1 if on else .45); cv2.circle(fr,(int(X),int(Yy)),4,(235,245,255),-1,cv2.LINE_AA)
    for f_ in (.25,.5,.75,.86): X,Yy=x+math.sin(mh*6.2832)*R*f_,y-math.cos(mh*6.2832)*R*f_; glow(fr,X,Yy,int(R*.16),'fff0c0',.5+.3*e)
    gx,gyy=cm.pt(cx,gy,.9); ref=cv2.resize(fr[int(max(0,gyy-H*.34)):int(gyy)][::-1],(W,int(H-gyy))) if gyy<H-4 else None
    if ref is not None: ref=cv2.GaussianBlur(ref,(0,0),9,sigmaY=22); fr[H-ref.shape[0]:]=cv2.addWeighted(fr[H-ref.shape[0]:],1,ref,.42,0)
    s=math.sin(t*1.4); act(fr,cm,1.1,cx,H*V(.955,.93),S*V(.41,.54),lambda c:(fig(c,'he',-10,0,tilt=4+2*s,hip=(0,-47-.8*abs(math.sin(math.pi*b))),hands=((-13,-47),(10,-49))),fig(c,'she',10,0,lean=s,tilt=-7,hip=(0,-45-.8*abs(math.sin(math.pi*b))),hands=((-10,-49),(15,-52)),hair=(2*s,25),skirt=(2*s,2))),rim='ff9ad0',shade=('2a1050',.30)); motes(fr,t,18,'ffd890',size=4); return fr,e
# ---- 11 dancing on the stars
def s_stars(t):
    fr=base(); e=M.level(t); kk=M.kick(t); q=t-104.2; c2=ez((t-114.6)/2.2); cm=Cam(1.0+.07*ez(q/10)+.16*c2+.006*kk,fy=H*V(.62,.68)); hy=H*V(.60,.64)
    def sk():
        a=over(sky([(0,'050a30'),(.25,'10206a'),(.45,'3a2f9a'),(.56,'a8469e'),(.64,'ff8a8a'),(1,'ff8a8a')]),cloud(W*.05,hy+10,W*.55,H*.17,101,tones=('2a2a80','5a3a9a','b0559e','ffa09a')),cloud(W*.98,hy+10,W*.55,H*.20,102,tones=('2a2a80','5a3a9a','b0559e','ffa09a'))); return a
    a=Y('s0',sk); st=Y('s1',lambda:stars(900,21,.75)); cm.put(fr,a,.1); cm.put(fr,cv2.max(st,cv2.convertScaleAbs(Y('s1b',lambda:stars(260,22,.6,milky=False)),alpha=.5+.5*abs(math.sin(t*1.3)))) if False else st,.05)
    v=(t-108.0)/.9
    for t0,xa,ya in ((106.8,.15,.10),(110.4,.85,.08),(113.2,.35,.05),(117.5,.75,.12),(121,.2,.1)):   # shooting stars
        v=(t-t0)/.8
        if 0<v<1: X,Yy=W*xa+v*S*.42*(1 if xa<.5 else -1),H*ya+v*S*.2; dd=(1 if xa<.5 else -1); o=np.zeros_like(fr); cv2.line(o,(int(X),int(Yy)),(int(X-dd*S*.16*(1-v)),int(Yy-S*.076*(1-v))),(255,240,220),3,cv2.LINE_AA); cv2.add(fr,cv2.convertScaleAbs(o,alpha=math.sin(math.pi*v)),fr); glow(fr,X,Yy,40,'fff0e0',math.sin(math.pi*v))
    Yh=int(cm.pt(0,hy,.1)[1]); n=H-Yh; src=fr[max(0,Yh-int(n*1.0)):Yh][::-1]; src=cv2.resize(src,(W,n)); yy,xx=np.mgrid[0:n,0:W].astype(np.float32); d=yy/n; mx=xx+(3+16*d)*np.sin(yy/(5+22*d)+t*2.2)*.6; src=cv2.remap(src,mx,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); fr[Yh:]=cv2.convertScaleAbs(cv2.addWeighted(src,.80,np.full_like(src,(70,20,24)),.45,0)); glow(fr,cx,Yh,int(S*.7),'ff9a90',.35+.2*e)
    gx,gy=cm.pt(cx,H*V(.80,.84)); b=beat(t); o=np.zeros((H,W,3),np.uint8)
    for k in range(5):
        v=(b/2+k/5*1)%1 if False else ((b+k*2)%10)/10; r=S*(.05+.62*v); a_=(1-v)**1.4
        cv2.ellipse(o,(int(gx),int(gy)),(int(r),int(r*.24)),0,0,360,tuple(int(z*a_) for z in bgr('ffd8c0')),2+int(3*(1-v)),cv2.LINE_AA)
        for j in range(12): an=j/12*6.2832; cv2.line(o,(int(gx+math.sin(an)*r*.90),int(gy-math.cos(an)*r*.24*.90)),(int(gx+math.sin(an)*r*.985),int(gy-math.cos(an)*r*.24*.985)),tuple(int(z*a_) for z in bgr('fff0d0')),3,cv2.LINE_AA)
    cv2.add(fr,cv2.convertScaleAbs(o,alpha=.55+.3*e),fr); f=lambda c:dance(c,b); g_=1-.8*ez((t-115)/.6) if SNIP else 1
    act(fr,cm,1,cx,H*V(.80,.84),S*V(.56,.66),f,rim='ffc0b0',shade=('24206a',.45),flip=True,a=.45*g_); act(fr,cm,1,cx,H*V(.80,.84),S*V(.56,.66),f,rim='ffd0b8',shade=('2a2070',.16),a=g_)
    r=np.random.default_rng(8)   # floating lanterns
    for k in range(V(22,18)):
        x0,d_,p=r.random(),r.random(),r.random()*6; k1=ez((t-111-2.5*r.random())/2)
        if k1<=0: continue
        x0=x0 if abs(x0*W-cx)>S*.24 else (x0*W+(S*.34 if x0*W>cx else -S*.34))/W; X,Yy=x0*W+12*math.sin(t*.6+p),hy*(.98-.05*d_)-(t-111)*S*(.018+.034*d_); sz=S*(.012+.026*d_); glow(fr,X,Yy,int(sz*4),'ff9a40',.7*k1)
        dyn(fr,X,Yy,sz*3,sz*4,lambda c:(smooth(c,[(-sz*.7,sz),(-sz,-sz*.4),(-sz*.6,-sz*1.1),(sz*.6,-sz*1.1),(sz,-sz*.4),(sz*.7,sz)]),lin(c,0,-sz,0,sz,[(0,'ff8a4a',1),(1,'fff0a8',1)]),c.fill()),k1)
    return fr,e
# ---- 12 pulling the night back over the sunrise
def s_roof(t):
    e=M.level(t); q=t-123.8; cm=Cam(1.12-.10*ez(q/17),fy=H*V(.75,.75)); dn=ez((t-124)/9); hy=H*V(.62,.62); nt=base(); dw=base()
    cm.put(nt,Y('n0',lambda:over(sky([(0,'060a2c'),(.4,'101c58'),(.62,'2a3a86'),(1,'2a3a86')]))),.05); cm.put(nt,Y('n1',lambda:stars(800,31,.75)),.05)
    cm.put(dw,Y('n2',lambda:over(sky([(0,'2a3f96'),(.25,'8a5ab4'),(.42,'ff7a94'),(.54,'ffb070'),(.62,'ffe6a0'),(1,'ffe6a0')]),cloud(W*.2,hy+8,W*.7,H*.17,111,tones=('8a4aa0','e0609a','ff9a86','fff0b8')),cloud(W*.95,hy+8,W*.5,H*.14,112,tones=('8a4aa0','e0609a','ff9a86','fff0b8')))),.08)
    x,y=cm.pt(cx,hy+S*.05-S*.10*dn,.1); glow(dw,x,y,int(S*.7),'ffc060',.7*dn); cv2.circle(dw,(int(x*16),int(y*16)),int(S*.115*16),bgr('fff2b8'),-1,cv2.LINE_AA,4)
    pre=.18+.82*dn; dwn=cv2.addWeighted(nt,1-pre,dw,pre,0)
    p=ez((t-133.4)/6.6)   # the night is a curtain
    if p>0:
        X=np.arange(W,dtype=np.float32); Y1=np.arange(0,H,4,dtype=np.float32)[:,None]; ed=W*(1.10-1.32*p)+S*.05*np.sin(Y1/(S*.16)+t*1.6)+S*.03*np.sin(Y1/(S*.07)-t*2.1)+(Y1/H-.3)*S*.22; m=np.clip((X[None]-ed)/5,0,1); f=X[None]-ed; fold=(1+.34*np.sin(f/(S*.036)+np.sin(Y1/(S*.3)+t))*np.exp(-np.clip(f,0,None)/(S*.55)))*(.80+.2*np.clip(f/(S*.4),0,1))+.9*np.exp(-(f/(S*.012))**2)
        m=cv2.resize(m.astype(np.float32),(W,H))[...,None]; fold=cv2.resize(fold.astype(np.float32),(W,H))[...,None]; cl=np.clip(nt.astype(np.float32)*fold+14*fold,0,255); fr=(dwn*(1-m)+cl*m).astype(np.uint8)
    else: fr=dwn
    def low(c): dashsea(c,hy,'8a5a9a','1c1c5a',13,'ffd0b0',150)
    sea_=Y('n3',lambda:lay(low)); cm.put(fr,sea_,.35); 
    lit=dn*(1-p); glitter(fr,t,x,cm.pt(0,hy,.35)[1],H*.9,S*.10,S*.3,'ffd890',90,.2+.8*lit)
    ry=H*V(.80,.80)
    def roof(c):
        palm(c,W*V(.05,-.02),H*1.05,H*V(.75,.50),W*.05,'141440','6a5aa8',13); palm(c,W*V(.93,1.0),H*1.08,H*V(.70,.52),-W*.03,'141440','6a5aa8',14)
        poly(c,[(-PX,ry+S*.10),(cx,ry),(W+PX,ry+S*.10),(W+PX,H+PY),(-PX,H+PY)],'7a3a5e')
        for j in range(8):
            for k in range(-24,25): X=cx+k*S*.062+(S*.031 if j%2 else 0); Yy=ry+S*.02+j*S*.045+abs(X-cx)*.10*S/900; c.arc(X,Yy,S*.031,0,3.15); col(c,('8a4468','7a3a5e','6b3254')[(k+j)%3]); c.fill(); c.arc(X,Yy,S*.031,.3,2.8); c.set_line_width(2); col(c,'d07a80',.45); c.stroke()
        c.move_to(-PX,ry+S*.10); c.line_to(cx,ry); c.line_to(W+PX,ry+S*.10); c.set_line_width(12); col(c,'c06a78'); c.stroke()
    cm.put(fr,Y('n4',lambda:lay(roof)),1); s=math.sin(t*.8); up=ez((t-131.6)/1.8)*(1-ez((t-139.4)/2)); hy_=-54-44*up
    act(fr,cm,1,cx,ry+S*.012,S*V(.66,.72),lambda c:(seated(c,'he',-13,lean=2,tilt=6,hands=((-9,-6),(9,-6))),seated(c,'she',10,lean=-9,tilt=-14+2*s,hands=((-11,-9),(13+9*up-14*p*up,-5-57*up)),hair=(4+s,24))),rim='ffc890',shade=('1c1c58',.42-.2*lit)); motes(fr,t,14,'fff0d0',size=3,a=.7,y0=.05,y1=.6); return fr,e
# ---- 13 running into the sunrise
def s_run(t):
    fr=base(); e=M.level(t); kk=M.kick(t); q=t-141.7; c2=ez((t-151.9)/1.4); hy=H*V(.60,.62); cm=Cam(1.0+.10*ez(q/10)+.16*c2+.008*kk,dy=8*math.sin(q*2.6),dx=20*math.sin(q*.5),fy=hy+S*.1); R=S*V(.34,.38)*(1+.08*ez(q/18))
    cm.put(fr,Y('u0',lambda:over(sky([(0,'2f7fe0'),(.18,'7ab0f0'),(.36,'ffb0c0'),(.5,'ffd08a'),(.6,'fff0b8'),(1,'fff0b8')]),cloud(W*V(.12,.0),H*.36,W*.55,H*.24,121,tones=('d07ab0','ff9ab0','ffd0b0','ffffff')),cloud(W*V(.9,1.0),H*.32,W*.5,H*.22,122,tones=('d07ab0','ff9ab0','ffd0b0','ffffff')))),.1,ox=q*3)
    sy=hy-S*V(.23,.26); x,y=cm.pt(cx,sy,.2)
    def rays(c):
        for k in range(16): a=k/16*6.2832+t*.05; c.move_to(0,0); c.line_to(math.cos(a-.07)*W,math.sin(a-.07)*W); c.line_to(math.cos(a+.07)*W,math.sin(a+.07)*W); c.close_path(); c.set_source_rgba(1,.95,.75,.13+.08*e); c.fill()
    o=patch(W//2,H//2,lambda c:(c.scale(.5,.5),c.translate(x,y),rays(c))); comp(fr,cv2.resize(o,(W,H)))
    sunclock(fr,cm,.2,cx,sy,R,.5,.625,None,e,ink='ff5a5a',cols=('fffbe0','ffe08a','ffa860'))
    cm.put(fr,Y('u1',lambda:over(cloud(W*.02,hy+10,W*.6,H*.13,123,tones=('d07ab0','ff9ab0','ffd0b0','fffbe8')),cloud(W*1.0,hy+10,W*.6,H*.15,124,tones=('d07ab0','ff9ab0','ffd0b0','fffbe8')))),.25,ox=-q*4)
    def sea_(c):
        dashsea(c,hy,'ffb08a','2fb0c0',14,'ffffff',160); g=[(-PX,H*V(.80,.78))]+[(W*k/10,H*V(.735,.735)+S*.018*math.sin(k*1.3)) for k in range(0,11)]+[(W+PX,H*V(.79,.78)),(W+PX,H*1.3),(-PX,H*1.3)]
        smooth(c,g); col(c,'fffaf0',.95); c.fill(); c.translate(0,S*.018); smooth(c,g); lin(c,0,H*.74,0,H,[(0,'ffd9a0',1),(1,'e89a78',1)]); c.fill(); r=np.random.default_rng(3)
        for _ in range(500): yy=H*.78+r.random()**.7*H*.36; c.arc(r.uniform(-PX,W+PX),yy,r.uniform(1,3),0,7); col(c,'b86a5a',.35); c.fill()
    cm.put(fr,Y('u2',lambda:lay(sea_)),.8); glitter(fr,t,x,hy,H*V(.74,.74),R*.5,R*.9,'fffbe0',120,.9)
    cm.put(fr,Y('u3',lambda:lay(lambda c:(palm(c,W*V(.02,-.04),H*1.02,H*V(.86,.60),W*V(.07,.08),'2a6a5a','ffd890',15),palm(c,W*V(.98,1.05),H*1.05,H*V(.92,.62),-W*V(.06,.08),'2a6a5a','ffd890',16)))),1.3)
    for k in range(9):   # gulls
        X=(W*(.1+.09*k)+q*30*(1+k%3*.4))%W; Yy=H*(V(.10,.15)+.05*(k%4))+10*math.sin(t+k); f=math.sin(t*7+k)*S*.010; w=S*.018; cv2.polylines(fr,[np.int32([(X-w,Yy-f),(X-w*.4,Yy-abs(f)*.2-4),(X,Yy),(X+w*.4,Yy-abs(f)*.2-4),(X+w,Yy-f)])],False,bgr('8a4a80'),3,cv2.LINE_AA)
    run=1-ez((t-152)/1.6); ph=beat(min(t,152))*1.0+max(0,t-152)*.9*0; gy_=H*V(.93,.90); 
    if run>.5: g=lambda c:(c.save(),c.scale(1,.16),rad(c,0,4,34,'8a3a5a',.6),c.restore(),walkers(c,beat(t)*2,run=.75))
    else: g=lambda c:(c.save(),c.scale(1,.13),rad(c,0,0,34,'8a3a5a',.6),c.restore(),dance(c,beat(t)))
    act(fr,cm,1,cx,gy_,S*V(.52,.60),g,rim='fff6c8',side=1,shade=('c0507a',.12)); petals(fr,t,44,('ff6f8d','ffb0a0','ff8fb8','ffffff'),wind=120,fall=70,size=13); return fr,e
# ---- 14 two jackets
def s_end(t):
    fr=base(); e=M.level(t); q=ez((t-160.6)/16); cm=Cam(1.16-.12*q,fx=W*V(.68,.5),fy=H*V(.55,.7)); cm.put(fr,Y('t0',lambda:over(sky([(0,'5ab8ea'),(.3,'a8e2ea'),(.5,'ffeccb'),(1,'ffeccb')]),cloud(W*.25,H*.44,W*.6,H*.2,81,tones=('8ab8d8','c4e2ee','fff6e6','ffffff')))),.1)
    cm.put(fr,Y('t2',lambda:lay(lambda c:(dashsea(c,H*V(.50,.45),'3fc0c8','2a8ab0',3,'ffffff'),palm(c,W*V(.52,.66),H*V(.8,.62),H*V(.58,.38),-60,'1f6a5c','7fd08a',4),palm(c,W*V(.22,.16),H*V(.85,.66),H*V(.50,.36),50,'1f6a5c','7fd08a',8)))),.3); s=math.sin(t)
    x,y,w,h=win_geo(); act(fr,cm,.8,x+w*V(.27,.27),y+h*1.20,S*V(.34,.30),lambda c:(fig(c,'he',-8,0,tilt=8,hands=((-13,-46),(9,-60))),fig(c,'she',8,0,lean=-5,tilt=-14,hands=((-9,-58),(13,-46)),hair=(3+s,25))),rim='fff0c0')
    TX,CX,CH=W*V(.86,.80),W*V(.68,.46),H*V(.46,.27)
    def rm(c):
        room(c,'ffd9a0','ffb98a','e08a62','b05a52'); curtain(c,x-w*.10,y-20,w*.16,h*1.08,'fff6e4','ffe2c4',1); curtain(c,x+w*.94,y-20,w*.16,h*1.08,'fff6e4','ffe2c4',-1); table(c,TX,FL+H*.05,W*V(.30,.62),H*V(.30,.17),'d08a5e','9a5648'); poly(c,[(CX-CH*.3,FL+H*.095),(CX+CH*.5,FL+H*.095),(CX+CH*.9,FL+H*.12),(CX,FL+H*.12)],'8a4048',.3); chair(c,CX,FL+H*.09,CH,'d9945f','a8644a'); jacket(c,CX,FL+H*.09,CH,'5a7ab0','43609a','7a9acc',dx=-7); jacket(c,CX,FL+H*.09,CH*.97,'ffc23d','e39a2c','ffd871',dx=5)
        r=np.random.default_rng(4); [ (c.save(),c.translate(TX+r.uniform(-.12,.12)*W,FL+H*.05-H*V(.30,.17)-3),c.scale(1,.5),c.arc(0,0,9,0,7),c.restore(),col(c,'ff6f86'),c.fill()) for _ in range(6)]
    cm.put(fr,Y('e1',lambda:lay(rm)),1); wallclock(fr,cm,*CK,.5,.625,ring='3fb0b8'); a,b_=cm.pt(x+w*.1,y+h,1); addpoly(fr,[(a,b_),(a+w,b_),(a+w*1.5,H),(a+w*.35,H)],'ffe0a0',.22,12); motes(fr,t,22,'fff6d0',size=4,a=.8); petals(fr,t,8,wind=40,fall=30,size=10); return fr,e
SC=[(10.45,s_sun),(19.6,s_kitchen),(28.0,s_rain),(37.55,s_clocks),(47.0,s_ride),(57.45,s_beach),(67.3,s_atoll),(85.2,s_toast),(94.78,s_light),(104.25,s_wheel),(123.7,s_stars),(141.75,s_roof),(160.6,s_run),(999,s_end)]
if VERT and SNIP: SC[8]=(S0-.02,s_light)
LY=Lyrics(L,skip=(0,),base='fffaf0',hot='ffd34d',y=H*V(.905,.37),size=V(84,100))
_cur=[None]
def frame(t):
    i=next(k for k,(b,_) in enumerate(SC) if t<b)
    if _cur[0]!=i: _L.clear(); _cur[0]=i   # free the last scene's layers
    fr,e=SC[i][1](t); b=SC[i][0]
    if i<len(SC)-1 and t>b-.3 and not(SNIP and i<9): n,_=SC[i+1][1](t); k=ez((t-b+.3)/.3); fr=cv2.addWeighted(fr,1-k,n,k,0)
    day=SC[i][1] in (s_toast,s_run,s_end); fr=grade(fr,e*(.15 if day else .7),bloom=-.22 if day else .20)
    if VERT and SNIP:
        text(fr,"For the one you lose track",font('story',66),cx,H*.185,'ffffff',ez((97.9-t)/.4)); text(fr,"of time with",font('story',66),cx,H*.185+78,'ffffff',ez((97.9-t)/.4))
        if t<114.95: LY.draw(fr,t)
        cta(fr,t,115.0,'Half Past You')
    else:
        a=ez((6.6-t)/.6)
        if t<7: X=V(W*.265,cx); y0=H*V(.25,.13); f=font('title',V(178,168)); text(fr,'G9 Media presents',font('story',50),X,y0-92,'ffe2b0',a*ez((t+.2)/.3)); [text(fr,w,f,X,y0+j*V(172,160),('fff6e0','ffd34d')[j],a) for j,w in enumerate(('Half Past','You'))]
        LY.draw(fr,t)
        k=ez((t-168.6)/.9)
        if k>0:
            fr=cv2.convertScaleAbs(fr,alpha=1-.5*k); f=font('title',V(150,128)); text(fr,'Half Past You',f,cx,H*.30,'fff6e0',k); text(fr,'Created and produced by G9 Media',font('story',V(62,54)),cx,H*.30+V(200,180),'ffd34d',ez((t-169.2)/.8)); text(fr,'Subscribe for new songs',font('story',V(46,44)),cx,H*.30+V(290,260),'fff6e0',ez((t-169.8)/.8))
    logo(fr); f=ez((S1-t)/.8); return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__': main(frame,S0,S1)
