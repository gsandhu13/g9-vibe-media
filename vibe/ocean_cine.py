from oceanroom import *
import oceanroom as K
from lines import load
SNIP=VERT and os.environ.get('SNIP','1')=='1'
S0,S1=(125.35,150.1) if SNIP else (0,150.1)
L=load(); M=Music(); _L=K._Y
BT=[b['time_s'] for b in json.load(open('beats.json'))['beats']]
def beat(t): return float(np.interp(t,BT,range(len(BT)))) if t<BT[-1] else len(BT)-1+(t-BT[-1])/.53
Y=YY
def base(): return np.zeros((H,W,3),np.uint8)
def addpoly(fr,pts,h,a,blur=5):
    o=np.zeros((H//4,W//4,3),np.uint8); cv2.fillPoly(o,[np.int32([(p[0]*4,p[1]*4) for p in pts])],bgr(h),cv2.LINE_AA,4); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),blur),(W,H),interpolation=cv2.INTER_LINEAR),alpha=a),fr)
def prog(t,a,b): return min(1,max(0,(t-a)/(b-a)))
WN=[(0,'060b28'),(.4,'14224f'),(.75,'35477f'),(1,'6f7fb4')]; WARM='ffb86a'
CW=('1b2858','2e3f78','5468a4','93a6d6')
def room(c,fl,w0='262450',w1='4d3f7c',f0='74506a',f1='1d1638',pap=True):
    c.rectangle(-PX,-PY,LW,LH); lin(c,0,-PY,0,fl,[(0,w0,1),(1,w1,1)]); c.fill()
    if pap: [(c.rectangle(k*S*.11,-PY,S*.055,fl+PY),col(c,'ffffff',.022),c.fill()) for k in range(-3,24)]
    c.rectangle(-PX,fl,LW,LH); lin(c,0,fl,0,H+PY,[(0,f0,1),(1,f1,1)]); c.fill(); [(c.move_to(cx+k*S*.13,fl),c.line_to(cx+k*S*.36,H+PY),c.set_line_width(2.5),col(c,'1a1230',.55),c.stroke()) for k in range(-10,11)]; c.rectangle(-PX,fl-S*.035,LW,S*.035); col(c,'d9cbe0'); c.fill(); c.rectangle(-PX,fl-S*.006,LW,S*.006); col(c,'1a1230',.6); c.fill()
def duo(fr,cm,d,x,y,h,fn,rim='fff0b0',side=1,sh=(None,0),wide=2.8,tall=1.75,k=.9,a=1): act(fr,cm,d,x,y,h,fn,rim=rim,side=side,shade=sh if sh[0] else None,wide=wide,tall=tall,k=k,a=a)
def cheer(c,b,gap=12,pm=HIM,pw=HER,up=1,sk=(0,0)):
    """two people from behind, arms up, bouncing on the beat"""
    s=math.sin(math.pi*b); j=-abs(s)*2.2
    fig(c,'he',-gap,0,pal=pm,hip=(0,-47+j),tilt=4*s,hands=((-17-3*s,-103*up-48*(1-up)+2*s),(gap*.9,-54)),elb=(-1,-1),feet=((-4.5,-1.5),(4.5,-1.5))); fig(c,'she',gap,0,pal=pw,hip=(0,-45+j),tilt=-4*s,hands=((-gap*.9,-54),(17+3*s,-101*up-48*(1-up)-2*s)),elb=(1,1),feet=((-4,-1.5),(4,-1.5)),hair=(4*s,25),skirt=(3*s,2+abs(s)*2))
# ---- 1 the wave comes out of the wall
def s_hook(t):
    fr=base(); e=M.level(t); q=prog(t,0,6.35); cm=Cam(1.10-.08*ez(q)+.012*M.kick(t),fx=W*V(.5,.5),fy=H*.66,dx=V(20,10)*(q-.5)); fl=H*V(.74,.76); x0,x1=W*V(-.16,-.16),W*V(.755,1.16)
    wx,wy,ww,wh=V((W*.815,H*.25,S*.235,S*.33),(W*.60,H*.245,S*.30,S*.36))
    def bg(c): room(c,fl); wframe(c,wx,wy,ww,wh); radiator(c,wx+ww*.06,fl-S*.045,ww*.88,S*.15) if not VERT else None
    cm.put(fr,Y('a0',lambda:lay(bg)),.6); wsnow(fr,cm,.6,wx+ww*.04,wy+wh*.03,ww*.92,wh*.88,t)
    o=base(); OV(o,cm,t,'a',H*V(.50,.56),(W*V(.665,.28),H*V(.20,.36),S*.080),amp=40,e=e); boil(o,t); m=warpm(cm,Y('am',lambda:ragged(x0,V(-PY,H*.155),x1,fl+4,4,V(.05,.02)) if not VERT else ragged(x0,-PY,W*1.16,fl+4,4,.02)),.6)
    if VERT: m=cv2.subtract(m,warpm(cm,Y('am2',lambda:cv2.cvtColor(lay(lambda c:(rrect(c,wx-26,wy-34,ww+52,wh+70,8),col(c,'ffffff'),c.fill())),cv2.COLOR_BGRA2GRAY)),.6))
    fr=through(fr,o,m); gl,_=cm.pt(x1,0,.6); not VERT and glow(fr,gl,fl-S*.1,int(S*.5),'35c3c8',.18)
    lv=H*.79-(H*.79-fl+4)*ez(.6+1.2*q); wav(fr,t,lv,H*1.04,SEA[1:],30,6,300,sp=1.3); breaker(fr,cm,.9,W*V(.27,.26),lv+S*.05,S*V(.40,.44)*(.92+.08*math.sin(t*1.1)),t,reach=.75+.25*math.sin(t*1.1)); spray(fr,t,W*V(.43,.55),lv+S*.02,S*.14,46,sz=7)
    b=beat(t); duo(fr,cm,1,W*V(.66,.66),H*V(.835,.83),S*V(.44,.46),lambda c:cheer(c,b),rim='fff4c0',side=-1,sh=('1a2a5a',.10)); wav(fr,t,H*V(.845,.84),H*1.05,SEA[1:],26,4,300,seed=2,i0=1,sp=1.3); return fr,e
# ---- 2 blue on the walls, cardboard moon
def s_roll(t):
    fr=base(); e=M.level(t); q=prog(t,6.35,10.4); cm=Cam(1.0+.07*ez(q),fx=W*.6,fy=H*.4,dx=-10+20*q); cm.put(fr,Y('b0',lambda:lay(lambda c:room(c,H*V(1.05,.86)))),.9); rows=V(5,8); hh=H*V(.205,.105); y0=H*V(-.06,-.02)
    p=(.22+.78*ez(prog(t,6.0,10.0)))*rows; xa,xb=W*V(.04,.03),W*V(.97,.97); m=np.zeros((H,W),np.uint8); r=np.random.default_rng(7); hd=(0,0)
    for i in range(rows):
        g=min(1,max(0,p-i))
        if g<=0: break
        a,bb=(xa,xa+(xb-xa)*g) if i%2==0 else (xb-(xb-xa)*g,xb); y=y0+i*hh; pts=[]
        for k in range(13): pts.append((a+(bb-a)*k/12,y+r.uniform(-4,4)))
        pts+=[(x,yy+hh*1.10) for x,yy in pts[::-1]]; cv2.fillPoly(m,[P16(pts)],255,cv2.LINE_AA,4); hd=(bb if i%2==0 else a,y+hh*.55)
        for _ in range(9): X=a if r.random()<.5 else bb; yy=y+r.random()*hh; l=r.uniform(.01,.045)*S; cv2.line(m,(int(X-l),int(yy)),(int(X+l),int(yy)),255,int(r.uniform(4,12)),cv2.LINE_AA)
    o=base(); OV(o,cm,t,'b',H*V(.66,.62),None,amp=36,clt=('7fc4d8','c9ece4','fff4dc','ffffff')); boil(o,t); fr=through(fr,o,m); hx_,hy_=hd
    R=S*.15; ex,ey=hx_,hy_; uh=S*V(1.05,.86)/100; gyy=H*V(1.22,1.02); px=min(W*.84,max(W*.05,hx_-S*V(.34,.30))); sx,sy=px+2*uh,gyy-77*uh; a=math.atan2(ey+hh*.62-sy,ex-sx); g=(sx+math.cos(a)*23*uh,sy+math.sin(a)*23*uh); g2=(sx+math.cos(a)*13*uh,sy+math.sin(a)*13*uh+7*uh); a=math.atan2(ey+hh*.62-g2[1],ex-g2[0])
    def rl(c):
        c.move_to(g2[0]-math.cos(a)*S*.10,g2[1]-math.sin(a)*S*.10); c.line_to(ex,ey+hh*.62); c.set_line_width(13); col(c,'d9a45c'); c.stroke(); c.move_to(ex,ey+hh*.62); c.line_to(ex,ey+hh*.50); c.line_to(ex+hh*.16,ey+hh*.50); c.line_to(ex+hh*.16,ey); c.set_line_width(7); col(c,'c9ced8'); c.stroke(); rrect(c,ex-S*.030,ey-hh*.50,S*.060,hh*1.0,16); lin(c,ex-S*.03,0,ex+S*.03,0,[(0,'2fc0d0',1),(.4,'8fe8e4',1),(1,'0d7fa6',1)]); c.fill()
    s,c=surf(W,H); rl(c); s.flush(); comp(fr,np.frombuffer(s.get_data(),np.uint8).reshape(H,-1,4)[:,:W].copy())
    mx,my=cm.pt(W*V(.50,.55),H*V(.235,.22)*(1-.9*(1-ez(prog(t,7.6,8.9)))),.5); sw=.10*math.sin(t*1.7); k=ez(prog(t,7.6,8.9))
    glow(fr,mx,my,int(S*.34),'fff0b0',.35*k); dyn(fr,mx,my,S*.5,H*2.1,lambda c:(c.rotate(sw),cmoon(c,S*.150,2)),a=min(1,k*3))
    act(fr,cm,0,px,gyy,uh*100,lambda c:(fig(c,'he',0,1,pal=HIM,lean=4,tilt=-10+10*math.sin(a),hands=(((g2[0]-px)/uh,(g2[1]-gyy)/uh),((g[0]-px)/uh,(g[1]-gyy)/uh)),elb=(-1,-1),knee=(-1,-1)),paintspots(c,((3.5,-70,1.6),(2,-62,1.1),(-1,-74,.9),(-2,-58,1.3))),paintspots(c,((3.8,-88,1.0),),'35c3c8')),rim='bff4f0',side=1,shade=('1a1c48',.10)); return fr,e
# ---- 3 one blue window in the snow
def facade(p,c,wins,x0,x1,gy,seed=3,wall='4a3560',dark='35264c',skip=None):
    bricks(c,x0,-PY,x1,gy,wall,dark,seed); r=np.random.default_rng(seed)
    for (x,y,w,h) in wins: l=(None,None,'ffcf86','ffb86a','f0a86a')[r.integers(5)]; bwin(c,x,y,w,h,l); bbars(c,x,y,w,h)
def s_out(t):
    fr=base(); e=M.level(t); q=prog(t,10.4,14.5); cm=Cam(1.0+.34*ez(q),fx=cx,fy=H*V(.47,.50)); w,h=S*.34,S*.40; x,y=cx-w/2,H*V(.47,.52)-h/2; gx,gy=S*V(.47,.44),S*.54
    ws=[(cx+i*gx-S*.10,H*V(.47,.52)+j*gy-S*.14,S*.20,S*.28) for i in range(-V(3,2),V(4,3)) for j in range(-V(2,3),V(2,3)) if (i,j)!=(0,0)]
    cm.put(fr,Y('c0',lambda:lay(lambda c:(facade('c',c,ws,-PX,W+PX,H+PY),bwin(c,x,y,w,h)))),1); X,Yy=cm.pt(x,y,1); z=cm.z; im=mini(w*z,h*z,t,.56,(.72,.24,.13),amp=.10); inset(fr,im,X,Yy); ww,hh=w*z,h*z
    b=beat(t); act(fr,cm,1,cx+w*.25,y+h*1.02,S*.27,lambda c:dance(c,b,10,False,HIM,HER),rim='fff4c0',side=1,shade=('12305a',.30)); dyn(fr,X+ww*.24,Yy+hh*.99,ww*.9,hh*1.9,lambda c:bpalm(c,hh*.62,.10*math.sin(t*2))) 
    cm.put(fr,Y('c1',lambda:lay(lambda c:(bbars(c,x,y,w,h),c.rectangle(x-w*.12,y+h,w*1.24,h*.08),col(c,'c8bccb'),c.fill(),rrect(c,x-w*.12,y+h-h*.055,w*1.24,h*.085,h*.035),col(c,'eef4ff'),c.fill()))),1); gx_,gy_=cm.pt(cx,y+h/2,1); glow(fr,gx_,gy_,int(S*.72),'35d3d0',.42+.16*e); pool(fr,gx_,gy_+hh*.9,S*.35,S*.2,'7fe3d6',.15); snow(fr,t,200,wind=40); flakes(fr,t,7); return fr,e
# ---- 4 the sofa is a boat
def boat(c,b,t,pm=HIM,pw=HER,arms=0):
    """sofa seen from behind with the two of them in it; 100 = adult height, waterline at 0"""
    s=math.sin(math.pi*b/2); c.save(); c.translate(0,6)
    for w_,x,pl in (('he',-15,pm),('she',15,pw)): sg=-1 if w_=='he' else 1; fig(c,w_,x,0,pal=pl,hip=(0,-26),legs=False,tilt=-sg*(5+4*s),lean=-sg*(3+2*s),hands=((-13,-30),(13,-30)) if not arms else (((-13,-72+3*s),(9,-34)) if w_=='he' else ((-9,-34),(13,-70-3*s))),hair=(3*s+4,22),skirt=(0,-3))
    sofa(c,92); c.restore()
def s_sofa(t):
    fr=base(); e=M.level(t); q=prog(t,14.5,22.6); cm=Cam(1.16-.14*ez(q),fx=cx,fy=H*.66,dx=-16+32*q); hy=H*V(.53,.56); OV(fr,cm,t,'d',hy,(W*V(.76,.72),H*V(.25,.30),S*.10),amp=50,e=e,i0=0,n=5,bot=H*V(.98,.98)); boil(fr,t)
    for k in range(4): g=t*.05+k*.23; X,Yy=cm.pt(W*(.1+(g%1)*.9),H*V(.22,.27)+S*.05*math.sin(k*3+t*.5),.3); dyn(fr,X,Yy,S*.12,S*.08,lambda c:gull(c,S*.032*(1-.12*k),math.sin(t*6+k*2)))
    if 19.0<t<22.6:   # the whale that wasn't on the paint chart
        g=(t-19.3)/2.6; x=W*V(.26,.26)+S*.34*(g-.5); y=hy+S*.16-S*.46*math.sin(math.pi*min(1,max(0,g))); a=-.75+1.7*g; X,Yy=cm.pt(x,y,.6)
        if 0<g<1: dyn(fr,X,Yy,S*.72,S*.72,lambda c:(c.rotate(a),whale(c,S*.56,ph=t*5)))
        for g0,xx in ((.12,-.12),(.95,.16)): abs(g-g0)<.24 and spray(fr,t,X,hy+S*.13,S*.14,50,seed=6,sz=8)
        wav(fr,t,hy+S*.085,H*1.02,SEA[1:],34,4,260,seed=1)
    bb=S*.012*math.sin(t*1.5); ro=.035*math.sin(t*1.2); X,Yy=cm.pt(W*V(.49,.5),H*V(.825,.81)+bb,1); u=S*V(.0052,.0054)*cm.z; dyn(fr,X,Yy-S*.3,S*1.15,S*1.5,lambda c:(c.translate(0,S*.3),c.rotate(ro),c.scale(u,u),c.save(),c.translate(40,-20),bpalm(c,92,.16*math.sin(t*1.5)),c.restore(),boat(c,beat(t),t)))
    wav(fr,t,H*V(.795,.79),H*1.05,SEA[1:],30,4,300,seed=3,i0=1)
    if False:
        cm.put(fr,Y('d5',lambda:lay(lambda c:[(c.move_to(s*0+X0,-PY),[c.line_to(X0+sg*S*(.05+.025*math.sin(k*1.7)+.012*math.sin(k*5.1)),-PY+k*S*.05) for k in range(28)],c.line_to(X0-sg*S*.9,LH),c.line_to(X0-sg*S*.9,-PY),c.close_path(),lin(c,0,0,0,H,[(0,'262450',1),(1,'4d3f7c',1)]),c.fill()) for s,X0,sg in ((0,W*.005,1),(1,W*.995,-1))])),1.1)
    return fr,e
# ---- 5 two tickets weigh more than the car
def s_scale(t):
    fr=base(); e=M.level(t); q=prog(t,22.6,26.35); cm=Cam(1.0+.08*ez(q),fx=cx,fy=H*.5); gy=H*V(.80,.74)
    def bg(c):
        c.rectangle(-PX,-PY,LW,LH); lin(c,0,0,0,gy,[(0,'1a1a42',1),(1,'4a3a72',1)]); c.fill(); wframe(c,W*V(.07,.08),H*V(.12,.17),S*V(.34,.34),S*V(.36,.38)); c.rectangle(-PX,gy,LW,LH); lin(c,0,gy,0,H,[(0,'b8764e',1),(1,'54303c',1)]); c.fill(); c.rectangle(-PX,gy,LW,S*.012); col(c,'e0a070'); c.fill()
    cm.put(fr,Y('e0',lambda:lay(bg)),.8); wsnow(fr,cm,.8,W*V(.07,.08)+8,H*V(.12,.17)+8,S*V(.33,.33),S*V(.33,.35),t); lx,ly=cm.pt(W*V(.55,.52),H*V(.02,.10),.8); glow(fr,lx,ly+S*.1,int(S*.85),WARM,.42); drop=ez(prog(t,23.1,23.5)); k=drop*(1+.35*math.exp(-3*max(0,t-23.5))*math.cos(9*(t-23.5))*(t>23.5)); a=-.10+.38*k; px,py=W*V(.52,.5),H*V(.34,.38); arm=S*V(.40,.34)
    X,Yy=cm.pt(px,py,1)
    def sc(c):
        col(c,'e0b050'); c.move_to(0,gy-py); c.line_to(0,0); c.set_line_width(S*.022); c.stroke(); rrect(c,-S*.13,gy-py-S*.03,S*.26,S*.035,10); c.fill(); c.save(); c.rotate(a); c.move_to(-arm,0); c.line_to(arm,0); c.set_line_width(S*.020); col(c,'f0c868'); c.stroke(); c.restore(); c.arc(0,0,S*.030,0,7); col(c,'ffe29a'); c.fill()
        for sg in (-1,1):
            ex,ey=sg*arm*math.cos(a),sg*arm*math.sin(a); py2=ey+S*.26
            for z in (-1,1): c.move_to(ex,ey); c.line_to(ex+z*S*.17,py2); c.set_line_width(3); col(c,'f4dca0'); c.stroke()
            if sg<0: c.save(); c.translate(ex,py2); snowcar(c,S*.30,'5a8ac8','2f4f92'); c.restore()
            else:
                for j,(ang,hh) in enumerate(((-.16,'ffffff'),(.10,'fff3d8'))):
                    c.save(); c.translate(ex+(j-.5)*S*.05,py2-S*.075-j*S*.012); c.rotate(ang); w,h=S*.27,S*.125; rrect(c,-w/2,-h/2,w,h,9); col(c,hh); c.fill(); c.rectangle(-w/2,-h*.5,w*.20,h); col(c,'f4503f'); c.fill(); c.move_to(w*.22,-h*.5); c.line_to(w*.22,h*.5); c.set_dash([7,6]); c.set_line_width(3); col(c,'b8a8b0'); c.stroke(); c.set_dash([])
                    for z,l in ((-.22,.30),(.0,.38),(.22,.24)): c.rectangle(-w*.24,h*z-3,w*l,6); col(c,'8a90a8'); c.fill()
                    c.save(); c.translate(w*.36,0); c.scale(.9,.9); c.move_to(-S*.014,0); c.curve_to(-S*.01,-S*.03,S*.014,-S*.03,S*.016,0); c.set_line_width(4); col(c,'149bb8'); c.stroke(); c.restore(); c.restore()
            c.move_to(ex-S*.18,py2); c.curve_to(ex-S*.12,py2+S*.06,ex+S*.12,py2+S*.06,ex+S*.18,py2); c.close_path(); col(c,'f0c868'); c.fill()
    dyn(fr,X,Yy,S*1.5,S*1.3,sc,z=cm.z); motes(fr,t,14,'ffe0a0',size=3,a=.5,y0=.2,y1=.8); return fr,e
# ---- 6 the jar
def s_jar(t):
    fr=base(); e=M.level(t); q=prog(t,26.35,30.35); cm=Cam(1.02+.10*ez(q),fx=cx,fy=H*.55,dx=12-24*q); gy=H*V(.72,.72)
    def bg(c):
        c.rectangle(-PX,-PY,LW,LH); lin(c,0,0,0,gy,[(0,'191a40',1),(1,'56406c',1)]); c.fill(); c.rectangle(-PX,gy-S*.02,LW,LH); lin(c,0,gy,0,H,[(0,'c08054',1),(1,'4e2c3a',1)]); c.fill(); rrect(c,W*V(.05,.05),H*V(.10,.17),S*.30,S*.40,8); col(c,'fff3dc'); c.fill(); c.rectangle(W*V(.05,.05),H*V(.10,.17),S*.30,S*.19); col(c,'52c6d8'); c.fill(); c.arc(W*V(.05,.05)+S*.20,H*V(.10,.17)+S*.08,S*.035,0,7); col(c,'ffe14a'); c.fill()
        for i in range(5):
            for j in range(4): x,y=W*V(.05,.05)+S*(.03+.05*i),H*V(.10,.17)+S*(.215+.045*j); rrect(c,x,y,S*.036,S*.030,3); col(c,'e4d6c4'); c.fill(); (i+j*5<11) and (c.move_to(x+4,y+4),c.line_to(x+S*.032,y+S*.026),c.move_to(x+S*.032,y+4),c.line_to(x+4,y+S*.026),c.set_line_width(4),col(c,'f4503f'),c.stroke())
    cm.put(fr,Y('f0',lambda:lay(bg)),.8); lx,ly=cm.pt(W*V(.60,.55),0,.8); glow(fr,lx,ly,int(S*1.0),WARM,.45)
    s=math.sin(t*1.3)
    act(fr,cm,.9,W*V(.27,.16),gy+S*.54,S*1.10,lambda c:fig(c,'he',0,1,pal=HIM,lean=5,tilt=10+2*s,hands=((20,-44),(24,-45)),elb=(-1,-1),legs=False),rim='ffd89a',side=1,shade=('1a1a40',.12)); act(fr,cm,.9,W*V(.73,.84),gy+S*.54,S*1.08,lambda c:fig(c,'she',0,-1,pal=HER,lean=-5,tilt=-10+2*s,hands=((-20,-44),(-24,-45)),elb=(1,1),legs=False,hair=(6+s,24)),rim='ffd89a',side=-1,shade=('1a1a40',.12))
    cm.put(fr,Y('f1',lambda:lay(lambda c:(c.rectangle(-PX,gy+S*.03,LW,LH),lin(c,0,gy,0,H,[(0,'c98a5c',1),(1,'4e2c3a',1)]),c.fill(),c.rectangle(-PX,gy+S*.03,LW,S*.010),col(c,'f0b480'),c.fill()))),1)
    X,Yy=cm.pt(cx,gy+S*.07,1)
    def jar(c):
        w,h=S*.27,S*.40; c.save(); c.scale(1,.14); c.restore(); rrect(c,-w/2,-h,w,h,S*.045); col(c,'bfe6f0',.20); c.fill(); r=np.random.default_rng(4)
        for k in range(17): x,y=r.uniform(-.38,.38)*w,-S*.018-r.random()*S*.045; c.save(); c.translate(x,y); c.scale(1,.55); c.arc(0,0,S*.026,0,7); c.restore(); col(c,('e8a83c','f4c860','c98a3a')[k%3]); c.fill_preserve(); c.set_line_width(2); col(c,'8a5a28'); c.stroke()
        for k in range(3):
            g=(t-26.5-k*.85)/.55
            if 0<g<1.02: yy=-h*1.5+(h*1.5-S*.07)*min(1,g)**2; c.save(); c.translate(S*.02*(k-1),yy); c.scale(max(.2,abs(math.cos(t*9+k))),1); c.arc(0,0,S*.027,0,7); c.restore(); col(c,'ffd870'); c.fill_preserve(); c.set_line_width(3); col(c,'a8702c'); c.stroke()
        rrect(c,-w/2,-h,w,h,S*.045); c.set_line_width(5); col(c,'e8fbff',.75); c.stroke(); c.move_to(-w*.38,-h*.86); c.line_to(-w*.38,-h*.25); c.set_line_width(9); col(c,'ffffff',.35); c.stroke(); rrect(c,-w*.53,-h*1.05,w*1.06,S*.035,8); c.set_line_width(5); col(c,'e8fbff',.8); c.stroke()
        c.save(); c.translate(0,-h*.56); c.rotate(-.05); rrect(c,-w*.42,-S*.055,w*.84,S*.11,5); col(c,'fff6e0'); c.fill(); c.restore()
    dyn(fr,X,Yy-S*.25,S*.5,S*.98,lambda c:(c.translate(0,S*.25),shade(c,S*.2,.45,'200c18'),jar(c)),z=cm.z); text(fr,'BEACH',font('punch',int(58*cm.z)),X,Yy-S*.265*cm.z,'f4503f',shadow=0); return fr,e
# ---- 7 the bus stop
def s_bus(t):
    fr=base(); e=M.level(t); q=prog(t,30.35,34.75); cm=Cam(1.0+.11*ez(q),fx=W*V(.52,.5),fy=H*.6,dx=-14+28*q); gy=H*V(.80,.79); cm.put(fr,Y('g0',lambda:sky(WN)),.04)
    cm.put(fr,Y('g1',lambda:lay(lambda c:(city(c,gy,5,'141c48','26336a',('ffcf7a','ffb060','9fc0ff'),hmin=200,hmax=V(560,900),lit=.28),))),.4); cm.put(fr,Y('g1b',lambda:lay(lambda c:gables(c,gy,8,S*.24,S*.34,S*.24,S*.40,('3a2f66','2f3a70','4a3568'),'141a40','dfe8ff',('ffd98f','ffc06a')))),.6)
    px,py,pw,ph=W*V(.60,.50),gy-S*.56,S*.37,S*.50
    def sh(c):
        snowbank(c,gy-S*.01,S*.008,3,'c4d2f6','5a6cae'); c.rectangle(px-S*V(.50,.42),gy-S*.70,S*V(.96,.90),S*.03); col(c,'1a2146'); c.fill(); rrect(c,px-S*V(.52,.44),gy-S*.745,S*V(1.0,.94),S*.055,S*.027); col(c,'f2f6ff'); c.fill(); [(c.rectangle(x,gy-S*.68,S*.016,S*.70),col(c,'1a2146'),c.fill()) for x in (px-S*V(.47,.40),px-S*.03,px+pw+S*.02)]; c.rectangle(px-S*V(.45,.38),gy-S*.66,S*V(.41,.34),S*.56); col(c,'a8c8f0',.12); c.fill(); c.rectangle(px-S*V(.45,.38),gy-S*.18,S*V(.40,.33),S*.025); col(c,'5a4a66'); c.fill(); c.rectangle(px-12,py-12,pw+24,ph+24); col(c,'1a2146'); c.fill(); c.rectangle(px,py,pw,ph); col(c,'52c6d8'); c.fill()
    cm.put(fr,Y('g2',lambda:lay(sh)),1); X,Yy=cm.pt(px,py,1); z=cm.z; inset(fr,mini(pw*z,ph*z,t*.0+2,.62,(.70,.24,.11),amp=.05,sp=.3),X,Yy); dyn(fr,X+pw*z*.25,Yy+ph*z*.97,pw*1.2,ph*1.9,lambda c:palm(c,0,0,ph*.62,ph*.10,'1f6a5a','3aa85e',3,n=9,size=.45,w=.05)); text(fr,'GO SOUTH',font('punch',int(64*z)),X+pw*z/2,Yy+ph*z*.80,'ffffff',shadow=.5); glow(fr,X+pw*z/2,Yy+ph*z/2,int(S*.52),'7fe3e0',.38); pool(fr,X+pw*z*.3,gy+S*.05,S*.5,S*.07,'7fe3d6',.35)
    s=math.sin(t*1.1); act(fr,cm,1,px-S*V(.20,.17),gy+S*.02,S*V(.50,.50),lambda c:(shade(c,26,.5),wc(c,'she',0,1,skate=False,tilt=12+2*s,lean=2,front=(7,-76+math.sin(t*9)*.6),back=(4,-50),hair=(-4,22),tail=(-15,10),wv=2*s,pal=dict(top='8a2f5a',top2='5f1f42',hat='f4503f',hat2='c23434',scarf='ffd98f',scarf2='d9a85a',mitt='f4503f',hair=HER['hair'])),[ (c.arc(8.3,-86+22*((t*.9+j*.5)%1),.75,0,7),col(c,'bfe8ff',1-((t*.9+j*.5)%1)),c.fill()) for j in range(2)]),rim='8ff0e8',side=1,shade=('0c1440',.18)); snow(fr,t,190,wind=-50); flakes(fr,t,6); return fr,e
# ---- 8 a kiss, and the note
def s_kiss(t):
    fr=base(); e=M.level(t); q=prog(t,34.75,37.5); cm=Cam(1.0+.12*ez(q),fx=cx,fy=H*V(.48,.52)); fl=H*V(.79,.79); dw,dh=S*V(.52,.60),S*V(.66,.80)
    def bg(c): room(c,fl,'3a2c58','7a5478','8a5a5c','2a1838'); rrect(c,cx-dw/2-22,fl-dh-22,dw+44,dh+24,4); col(c,'e9d9d6'); c.fill(); c.rectangle(cx-dw/2,fl-dh,dw,dh); lin(c,0,fl-dh,0,fl,[(0,'0c1642',1),(1,'4c62a0',1)]); c.fill(); c.save(); c.rectangle(cx-dw/2,fl-dh,dw,dh); c.clip(); gables(c,fl-S*.04,5,S*.16,S*.22,S*.14,S*.24,('2f3a70','3a2f66'),'141a40','dfe8ff',('ffd98f',)); snowbank(c,fl-S*.045,4,2,'dfe8ff','93a6d6'); c.restore(); x=cx+dw*.5+S*V(.26,.0); [(c.move_to(W*V(.17,.06),fl-S*.52),c.line_to(W*V(.17,.06)+S*.22,fl-S*.52),c.set_line_width(12),col(c,'c89a68'),c.stroke())]; scarftail(c,W*V(.17,.06)+S*.06,fl-S*.52,6,S*.26,3,'ffd98f','d9a85a',S*.035); scarftail(c,W*V(.17,.06)+S*.15,fl-S*.52,-4,S*.20,3,'2fc27c','1f9560',S*.032)
    cm.put(fr,Y('h0',lambda:lay(bg)),1); X,Yy=cm.pt(cx-dw/2,fl-dh,1); wsnow(fr,cm,1,cx-dw/2,fl-dh,dw,dh*.97,t,40); glow(fr,W*.5,H*.02,int(S*.9),WARM,.40)
    g=ez(prog(t,34.9,35.9)); b=beat(t); act(fr,cm,1,cx,fl+S*.03,S*V(.60,.62),lambda c:(shade(c,30,.5,'1a0c20'),fig(c,'he',-8.5,1,pal=dict(HIM,hair='1e1420'),hip=(1,-48),lean=4,tilt=12*g,hands=((12,-66),(12,-60)),elb=(-1,-1),knee=(-1,-1)),wc(c,'she',9,-1,skate=False,tilt=-3+13*g,lean=4,front=(11,-62),back=(9,-58),hat=False,hair=(-4,23),scarf=True,tail=(-9,12),pal=dict(top='8a2f5a',top2='5f1f42',scarf='ffd98f',scarf2='d9a85a',mitt='f4503f',hair=HER['hair']))),rim='ffdca0',side=-1,shade=('1a1a48',.10)); return fr,e
NOTE=[("Don't come home",39.15),("till 7:45.",40.9),("Trust me.",42.1)]
def s_note(t):
    fr=base(); e=M.level(t); q=prog(t,37.5,43.15); cm=Cam(1.12-.10*ez(q),fx=cx,fy=H*.5,rot=0)
    def bg(c):
        c.rectangle(-PX,-PY,LW,LH); lin(c,0,0,W,0,[(0,'2c6a86',1),(.5,'3c86a0',1),(1,'235a78',1)]); c.fill(); [(rrect(c,a*W,b*H,ww*W,hh*H,10),c.set_line_width(14),col(c,'1f5470',.75),c.stroke()) for a,b,ww,hh in V(((.03,-.1,.27,.62),(.70,-.1,.27,.62),(.03,.60,.27,.6),(.70,.60,.27,.6)),((.06,-.1,.88,.30),(.06,.72,.88,.4)))]; c.arc(W*V(.645,.86),H*V(.72,.66),S*.05,0,7); col(c,'f0c868'); c.fill(); c.arc(W*V(.645,.86)-6,H*V(.72,.66)-8,S*.022,0,7); col(c,'fff0b8'); c.fill()
    cm.put(fr,Y('i0',lambda:lay(bg)),.7); g=ez(prog(t,37.45,38.1)); sw=.03*math.sin(t*2)*(1+2*math.exp(-3*(t-37.5))); w,h=S*V(.66,.72),S*V(.56,.60); X,Yy=cm.pt(cx,H*V(.42,.42)+(1-g)*S*.2,1); u=cm.z
    def nt(c): c.rotate(-.012+sw*.3); rrect(c,-w/2+14,-h/2+20,w,h,4); col(c,'0c2238',.45); c.fill(); c.move_to(-w/2,-h/2); c.line_to(w/2,-h/2); c.line_to(w/2,h/2-S*.08); c.line_to(w/2-S*.09,h/2); c.line_to(-w/2,h/2); c.close_path(); lin(c,0,-h/2,0,h/2,[(0,'ffe98a',1),(1,'ffd04a',1)]); c.fill(); poly(c,[(w/2,h/2-S*.08),(w/2-S*.09,h/2),(w/2-S*.075,h/2-S*.07)],'e0a830'); c.rectangle(-S*.09,-h/2-S*.03,S*.18,S*.06); col(c,'fff6dc',.75); c.fill(); paintspots(c,((w*.34,-h*.32,S*.020),(w*.39,-h*.24,S*.010),(w*.28,-h*.38,S*.008),(-w*.40,h*.36,S*.013))); k=ez(prog(t,42.3,42.8)); r=S*.055*k*(1+.12*M.kick(t)); r>2 and (c.translate(w*.22,h*.24),c.move_to(0,r*.9),c.curve_to(-r*1.5,-r*.2,-r*.7,-r*1.2,0,-r*.4),c.curve_to(r*.7,-r*1.2,r*1.5,-r*.2,0,r*.9),col(c,'f4503f'),c.fill())
    dyn(fr,X,Yy,w*1.3,h*1.4,nt,z=u); f=font('story',int(S*.070*u))
    for j,(s_,ts) in enumerate(NOTE):   # handwriting arrives letter by letter
        n=int(len(s_)*prog(t,ts-.1,ts+.9)); n and text(fr,s_[:n],f,X-w*.40*u,Yy-h*(.34-.235*j)*u-S*.0*j+(-.045)*0,'1f3f7c',anchor='l',shadow=0)
    return fr,e
# ---- 9 paint on your sleeve
def s_paint(t):
    fr=base(); e=M.level(t); q=prog(t,43.15,47.7); cm=Cam(1.0+.12*ez(q),fx=W*V(.45,.42),fy=H*V(.42,.46)); fl=H*V(.77,.79); dx=W*V(.43,.36); dw,dh=S*V(.48,.56),S*V(.68,.78)
    def bg(c): room(c,fl,'2e2550','6a4a76','7a5260','22163a'); rrect(c,dx-dw/2-22,fl-dh-22,dw+44,dh+24,4); col(c,'e9d9d6'); c.fill(); c.rectangle(dx-dw/2,fl-dh,dw,dh); lin(c,0,fl-dh,0,fl,[(0,'2a7fa6',1),(1,'7fe3d6',1)]); c.fill(); [(c.save(),c.translate(W*a,fl+b*S),c.scale(1,.35),c.arc(0,0,S*r_,0,7),c.restore(),col(c,'149bb8'),c.fill()) for a,b,r_ in ((V(.40,.30),.05,.018),(V(.47,.42),.085,.011),(V(.35,.18),.075,.013),(V(.43,.50),.10,.008))]
    cm.put(fr,Y('j0',lambda:lay(bg)),1); X,Yy=cm.pt(dx,fl-dh*.5,1); glow(fr,X,Yy,int(S*.62),'5fe0dc',.45+.1*math.sin(t*2)); glow(fr,W*.9,0,int(S*.7),WARM,.35); s=math.sin(t*1.6); g=ez(prog(t,43.2,44))
    act(fr,cm,1,dx,fl+S*.01,S*V(.62,.66),lambda c:(shade(c,30,.45,'0a1a30'),c.save(),c.translate(-20,0),pcan(c,15),c.restore(),fig(c,'he',0,1,pal=HIM,lean=-1+s,tilt=-4+3*s,hands=((-15,-44),(13,-60+s)),elb=(1,-1),knee=(-1,-1)),c.save(),c.translate(14.5,-61+s),c.rotate(.5),c.rectangle(-1,-14,2.2,15),col(c,'d9a45c'),c.fill(),c.rectangle(-2.4,-20,5,6.5),col(c,'149bb8'),c.fill(),c.restore(),paintspots(c,((3.6,-71,1.8),(6.0,-66.5,1.2),(1,-74,.9),(-2,-62,1.3),(1.5,-56,.9))),paintspots(c,((4.0+s*.1,-88.6,1.35),(5.2+s*.1,-86.9,.8),(1.8,-96.6,1.0)),'35c3c8')),rim='a8f4ee',side=-1,shade=('1a1c48',.06))
    act(fr,cm,1,dx+S*V(.56,.44),fl+S*.05,S*V(.62,.64),lambda c:(shade(c,26,.45,'1a0c20'),wc(c,'she',14*(1-g),-1,skate=False,tilt=-4+3*s,lean=1,front=(9,-76),back=(4,-52),hat=True,hair=(-4,23),tail=(-9,12),pal=dict(top='8a2f5a',top2='5f1f42',hat='f4503f',hat2='c23434',scarf='ffd98f',scarf2='d9a85a',mitt='f4503f',hair=HER['hair']))),rim='a8f4ee',side=-1,shade=('1a1a48',.16)); return fr,e
# ---- 10 a towel on the floor, and the waves behind the door
def doorl(c,x,fl,dw,dh,h1='3c6a8e',h2='2a4c70'):
    rrect(c,x-dw/2-24,fl-dh-24,dw+48,dh+26,4); col(c,'e4d4dc'); c.fill(); c.rectangle(x-dw/2,fl-dh,dw,dh); lin(c,x-dw/2,0,x+dw/2,0,[(0,h1,1),(1,h2,1)]); c.fill(); [(rrect(c,x+a*dw,fl-b*dh,dw*.34,dh*h,6),c.set_line_width(7),col(c,mix(h2,'000018',.35)),c.stroke()) for a,b,h in ((-.40,.93,.40),(.06,.93,.40),(-.40,.44,.34),(.06,.44,.34))]; c.arc(x+dw*.42,fl-dh*.48,dw*.045,0,7); col(c,'f0c868'); c.fill()
def s_towel(t):
    fr=base(); e=M.level(t); q=prog(t,47.7,51.75); cm=Cam(1.14-.10*ez(q),fx=cx,fy=H*.6,dx=-12+24*q); fl=H*V(.66,.62); dm=ez(prog(t,48.2,49.3))
    def bg(c): room(c,fl,'2a2450','5a4474','7a5668','1a1234'); doorl(c,cx,fl,S*1.0,S*1.9)
    cm.put(fr,Y('k0',lambda:lay(bg)),1); glow(fr,W*V(.05,.0),H*.05,int(S*.9),WARM,.55*(1-dm)); fr[:]=cv2.convertScaleAbs(fr,alpha=1-.38*dm); wv=.75+.25*math.sin(t*2.6)
    X0,y=cm.pt(cx-S*.5,fl,1); X1,_=cm.pt(cx+S*.5,fl,1); addpoly(fr,[(X0,y-4),(X1,y-4),(X1+S*.55,H*1.1),(X0-S*.55,H*1.1)],'2fc6c4',.50*dm*wv,14); addpoly(fr,[(X0,y-10),(X1,y-10),(X1,y+4),(X0,y+4)],'bffff4',1.0*dm,2)
    for k in range(7): g=((t*.33+k/7)%1); yy=y+S*.06+g*(H-y)*1.0; w=S*(.5+.55*g); o=[(cx+w*(j/20-.5)*2*.9,yy+S*.018*math.sin(j*.9+t*2+k*2)) for j in range(21)]; cv2.polylines(fr,[P16(o)],False,tuple(int(z*(.35+.5*(1-g))*dm) for z in bgr('8ff4ea')),int(2+5*g),cv2.LINE_AA,4) if False else None
    def tw(c):
        r=np.random.default_rng(2); p=[(-.56+1.12*k/16,-.045-.012*math.sin(k*1.3)-.006*r.random()) for k in range(17)]; b=[(-.57+1.14*k/16,.035+.010*math.sin(k*1.7+1)) for k in range(17)]; c.move_to(p[0][0]*S,p[0][1]*S); [c.line_to(a*S,z*S) for a,z in p[1:]]; c.curve_to(.60*S,-.03*S,.60*S,.03*S,b[-1][0]*S,b[-1][1]*S); [c.line_to(a*S,z*S) for a,z in b[::-1]]; c.curve_to(-.60*S,.03*S,-.60*S,-.03*S,p[0][0]*S,p[0][1]*S); c.close_path(); lin(c,0,-.05*S,0,.05*S,[(0,'fff4e0',1),(1,'c8a8b8',1)]); c.fill_preserve(); c.save(); c.clip(); [(c.rectangle((-.5+.22*k)*S,-S*.1,S*.05,S*.2),col(c,'f4503f',.85),c.fill()) for k in range(6)]; c.restore(); c.new_path(); [(c.move_to(a*S,z*S+4),c.curve_to((a+.02)*S,z*S+14,(a-.01)*S,z*S+26,(a+.01)*S,z*S+S*.05),c.set_line_width(3),col(c,'a88aa0',.6),c.stroke()) for a,z in p[1:-1:2]]
    X,Yy=cm.pt(cx,fl+S*.045,1); dyn(fr,X,Yy,S*1.5,S*.36,tw,z=cm.z); dm>.3 and motes(fr,t,22,'8ff4ea',size=4,a=.8*dm,y0=.55,y1=.95)
    for k in range(9): g=(t*.55+k*.37)%1; a=k*2.4; rx=S*.5*math.cos(a)*(.5+.5*g)+cx; dm>.5 and g<.6 and cv2.circle(fr,(int(rx),int(y+S*.12+S*.25*(k%3)/3)),int(S*.006*(1-g)+1),bgr('bffff4'),-1,cv2.LINE_AA)
    return fr,e
def s_waves(t):
    fr=base(); e=M.level(t); q=prog(t,51.75,56.15); cm=Cam(1.0+.14*ez(q),fx=cx,fy=H*.52); fl=H*V(.80,.79); dw,dh=S*V(.48,.60),S*V(.68,.86)
    cm.put(fr,Y('l0',lambda:lay(lambda c:(room(c,fl,'141434','2c2654','3c2c4c','0e0a22'),doorl(c,cx,fl,dw,dh,'2e5478','1e3858')))),1); wv=.72+.28*math.sin(t*2.7); u=cm.z
    for a,b,cc,d in ((-dw/2,-dh,dw/2,-dh),(dw/2,-dh,dw/2,0),(-dw/2,-dh,-dw/2,0),(-dw/2,0,dw/2,0)): p=[cm.pt(cx+a,fl+b,1),cm.pt(cx+cc,fl+d,1)]; cv2.line(fr,tuple(int(z) for z in p[0]),tuple(int(z) for z in p[1]),bgr('c8fff6'),int(5+3*wv),cv2.LINE_AA); [glow(fr,p[0][0]+(p[1][0]-p[0][0])*k/5,p[0][1]+(p[1][1]-p[0][1])*k/5,int(S*.17),'2fd0cc',.30*wv) for k in range(6)]
    for i in range(5):   # the sound of it: arcs rolling out on both sides of the door
        g=(t*.42+i/5)%1; rx=S*(.36+.62*g); ry=S*(.30+.30*g); al=math.sin(math.pi*g)**.8
        for sg in (-1,1): o=[(cx+sg*(math.cos(z)*rx),fl-dh*.5+math.sin(z)*ry) for z in np.linspace(-.62,.62,30)]; cv2.polylines(fr,[P16(o)],False,bgr(mix('241f4a','8ff4ea',.75*al)),int(S*(.010-.005*g))+1,cv2.LINE_AA,4)
    act(fr,cm,1.05,cx-S*.02,fl+S*.045,S*V(.56,.62),lambda c:(shade(c,26,.6,'04040e'),bk(c,'she',0,0,skate=False,hands=((-12,-50),(15+2*ez(q),-52)),tilt=7+2*math.sin(t*1.3),hat=True,tail=(5,20),wv=math.sin(t),feet=((-4,-3),(4,-3)),pal=dict(top='8a2f5a',top2='5f1f42',hat='f4503f',hat2='c23434',scarf='ffd98f',scarf2='d9a85a',mitt='f4503f',hair=HER['hair']))),rim='8ff4ea',side=1,shade=('0a0c2c',.35),k=1); pool(fr,cx,fl+S*.06,S*.45,S*.08,'2fd0cc',.40*wv); motes(fr,t,18,'8ff4ea',size=3,a=.6,y0=.2,y1=.85); return fr,e
# ---- 11 close your eyes
def s_eyes(t):
    fr=base(); e=M.level(t); q=prog(t,56.15,60.55); cm=Cam(1.0+.10*ez(q),fx=W*V(.42,.45),fy=H*V(.40,.45)); fl=H*V(1.02,.86); cm.put(fr,Y('m0',lambda:lay(lambda c:room(c,fl,'1c1a42','3a3064','4a3656','140e2a'))),.7); wv=.8+.2*math.sin(t*2.7); gx=W*V(1.0,1.02); [glow(fr,gx,H*k,int(S*V(.95,.9)),'2fd0cc',.34*(.6+.6*q)*wv) for k in (.15,.5,.85)]
    for i in range(7): yy=H*(.06+.13*i); o=[(gx-S*(.03+j*.085),yy+S*.022*math.sin(j*.9-t*2.4+i)) for j in range(9)]; cv2.polylines(fr,[P16(o)],False,bgr(mix('3a3064','7fe8e0',.5)),int(4+2*math.sin(t*2+i)),cv2.LINE_AA,4)
    s=math.sin(t*3.0); wk=math.sin(t*3.4); act(fr,cm,1,W*V(.40,.42)+S*.10*q,H*V(1.20,.97),S*V(1.14,.86),lambda c:(fig(c,'he',-10,1,pal=HIM,lean=6,tilt=6+1.5*s,hands=((16.0,-89.5),(16.5,-88.5)),elb=(1,1),knee=(-1,-1),feet=((-5-3*wk,-1.5),(4+3*wk,-1.5))),fig(c,'she',9.5,1,pal=HER,lean=3,tilt=-2+1.5*s,hands=((18,-56+2*s),(20,-58-2*s)),elb=(-1,-1),knee=(-1,-1),feet=((-4+3*wk,-1.5),(4-3*wk,-1.5)),hair=(-6,25)),tap(c,(12.6,-89.2),(17.6,-90.6),2.1,1.9,HIM['skin']),paintspots(c,((-8,-70,1.5),(-5,-64,1))),[(c.move_to(20.5,-85.2),c.curve_to(19.6,-84.0,18.6,-83.8,17.9,-84.4),c.set_line_width(.6),col(c,'7d2a2a'),c.stroke())] if False else None),rim='a8fff2',side=1,shade=('14143c',.20),k=1,wide=2.2); motes(fr,t,20,'a8fff2',size=4,a=.7,y0=.1,y1=.9); return fr,e
def s_open(t):
    fr=base(); e=M.level(t); q=prog(t,60.55,64.5); cm=Cam(1.0+.20*ez(q)**1.5,fx=cx,fy=H*V(.50,.52)); fl=H*V(.80,.80); dw,dh=S*V(.56,.66),S*V(.70,.90); op=ez(prog(t,60.9,64.1)); x0,y0=cm.pt(cx-dw/2,fl-dh,1); x1,y1=cm.pt(cx+dw/2,fl,1)
    cm.put(fr,Y('n0',lambda:lay(lambda c:(room(c,fl,'12122e','282250','30243e','0a081a'),rrect(c,cx-dw/2-24,fl-dh-24,dw+48,dh+26,4),col(c,'b8b0c8'),c.fill()))),1); inset(fr,mini(x1-x0,y1-y0,t,.58,(.60,.25,.10),amp=.07),x0,y0)
    k=1-op; w=(x1-x0)*max(.07,math.cos(op*1.45)); per=S*.07*op   # the door swings towards us, hinge on the left
    def dr(c): poly(c,[(x0,y0),(x0+w,y0-per),(x0+w,y1+per),(x0,y1)],'2e5478'); [(poly(c,[(x0+w*a,y0+(y1-y0)*b-per*a*(1-2*b)),(x0+w*(a+.36),y0+(y1-y0)*b-per*(a+.36)*(1-2*b)),(x0+w*(a+.36),y0+(y1-y0)*d+per*(a+.36)*(2*d-1)),(x0+w*a,y0+(y1-y0)*d+per*a*(2*d-1))],'1e3858')) for a in (.10,.54) for b,d in ((.07,.46),(.56,.92))]; c.arc(x0+w*.92,(y0+y1)/2,S*.02,0,7); col(c,'f0c868'); c.fill()
    s,c=surf(W,H); dr(c); s.flush(); comp(fr,np.frombuffer(s.get_data(),np.uint8).reshape(H,-1,4)[:,:W].copy())
    addpoly(fr,[(x0+w*.98,y1),(x1,y1),(x1+S*.5*op,H*1.05),(x0+w*.9-S*.25*op,H*1.05)],'7ff0e4',.50*op,10); [glow(fr,(x0+w+x1)/2,y0+(y1-y0)*z,int(S*(.25+.45*op)),'5fe4dc',.34*op) for z in (.2,.6)]
    act(fr,cm,1.1,cx+S*.11,fl+S*.035,S*V(.50,.56),lambda c:(shade(c,36,.6,'04040e'),fig(c,'he',-11,0,pal=HIM,tilt=5,hands=((-13,-47),(10,-52)),hip=(0,-47)),fig(c,'she',11,0,pal=HER,tilt=-3+3*math.sin(t*2),hands=((-10,-52),(13+op*2,-47-26*op)),hair=(2+3*op,25),skirt=(3*op,2+2*op))),rim='d8fff4',side=-1,shade=('0a0c2c',.58-.30*op),k=1); op>.3 and motes(fr,t,26,'d8fff4',size=4,a=op,y0=.2,y1=.9); return fr,e
# ---- 12 chorus: the whole room is sea
def s_reveal(t):
    fr=base(); e=M.level(t); q=prog(t,64.5,67.6); cm=Cam(1.22-.18*ez(q)+.015*M.kick(t),fx=cx,fy=H*.6); hy=H*V(.50,.53); OV(fr,cm,t,'o',hy,(W*V(.50,.5),H*V(.24,.30),S*.13),amp=56,e=e,bot=H*.95,sp=1.2); boil(fr,t)
    breaker(fr,cm,.8,W*V(.20,.16),H*V(.74,.74),S*V(.46,.44),t,reach=.9+.1*math.sin(t*2)); breaker(fr,cm,.8,W*V(.80,.86),H*V(.74,.74),S*V(.42,.40),t+1,flip=True,reach=.9)
    ph=(t-64.5)*2.6; act(fr,cm,1,cx,H*V(.80,.80)-S*.02*q,S*V(.44,.50),lambda c:walkers(c,ph,run=.9,gap=12,up=8,pm=HIM,pw=HER),rim='fff6c8',side=1,shade=('0c3a6a',.10)); spray(fr,t,cx,H*.80,S*.20,70,sz=8); wav(fr,t,H*V(.80,.80),H*1.05,SEA[1:],30,4,300,seed=2,i0=1,sp=1.4)
    return fr,e
# ---- 13 on the cardboard moon
def s_moon(t):
    fr=base(); e=M.level(t); q=prog(t,67.6,71.75); cm=Cam(1.0+.10*ez(q),fx=cx,fy=H*.45,dy=S*.02*(q-.5)); OV(fr,cm,t,'p',H*V(.74,.74),None,EVE,cols=('a8c4f0','5f8ad8','3a60b8','24408c','162a66'),amp=34,stars_=True,clt=('5a6ab8','8f9ce0','ffd0c8','fff0e0'),bot=H*1.0); boil(fr,t,a=5); sw=.10*math.sin(t*1.5); R=S*V(.27,.30); X,Yy=cm.pt(W*V(.50,.44),H*V(.40,.46),1); glow(fr,X,Yy,int(R*2.4),'ffe9a8',.45+.15*e)
    r=np.random.default_rng(9)
    for k in range(V(11,11)):   # paper stars on strings
        x,l=r.random(),r.uniform(.08,.42); x=W*x
        if abs(x-W*.5)<R*1.25 or (x>W*.84 and not VERT): continue
        a=.06*math.sin(t*1.3+k); xx=x+math.sin(a)*H*l; yy=H*l; cv2.line(fr,(int(x),0),(int(xx),int(yy)),bgr('dfe4ff'),1,cv2.LINE_AA); dyn(fr,xx,yy,S*.12,S*.12,lambda c:gstar(c,0,0,S*.030,a*3,math.cos(t*.9+k),1))
    b=beat(t); u=R/74
    def mn(c): c.translate(0,-H*1.2); c.rotate(sw); c.translate(0,H*1.2); cmoon(c,R,2); 
    def pp(c):
        c.translate(0,-H*1.2); c.rotate(sw); c.translate(0,H*1.2); c.translate(R*.18,R*.50); c.scale(u,u); s=math.sin(math.pi*b/2); c.rotate(.10)
        for x,P,w_ in ((-12,HIM,3.2),(12,HER,2.6)):
            for a in (-3.5,3.5): tap(c,(x+a,0),(x+a+3*math.sin(b*1.57+a+x),24),w_,1.9,P['leg'])
        seat2(c,'he',-12,8+3*s,HIM); seat2(c,'she',12,-9+3*s,HER)
    dyn(fr,X,Yy,R*3.4,R*3.4,lambda c:(mn(c),pp(c))); return fr,e
# ---- 14 kick off your boots
def s_boots(t):
    fr=base(); e=M.level(t); q=prog(t,71.75,76.15); cm=Cam(1.04+.05*ez(q),fx=cx,fy=H*.7,dx=-12+24*q); gy=H*V(.80,.78); OV(fr,cm,t,'q',H*V(.40,.50),(W*V(.16,.2),H*V(.14,.30),S*.08),amp=30,bot=H*V(.66,.70),e=e); 
    cm.put(fr,Y('q1',lambda:lay(lambda c:(snowbank(c,H*V(.64,.68),S*.008,7,'ffe9b8','e0a868','fff8e0'),[(c.arc(x,y,r_,0,7),col(c,'c98f56',.5),c.fill()) for x,y,r_ in zip(np.random.default_rng(3).uniform(-PX,W+PX,300),np.random.default_rng(4).uniform(H*.67,H*1.1,300),np.random.default_rng(5).uniform(1,3.4,300))]))),.9); boil(fr,t,a=5)
    for k in range(3): g=((t*.28+k*.33)%1); yy=H*V(.66,.70)+S*.10*math.sin(math.pi*g); o=[(W*j/24,yy+S*.014*math.sin(j*.9+k*2)+S*.008*math.sin(j*2.1+t)) for j in range(25)]; cv2.polylines(fr,[P16(o)],False,bgr(mix('ffe9b8','ffffff',1-g)),int(3+10*(1-g)),cv2.LINE_AA,4)
    b=beat(t); act(fr,cm,1,W*V(.57,.56),gy+S*.03,S*V(1.10,.92),lambda c:(shade(c,52,.35,'5a3020'),dance(c,b,12,False,HIM,HER)),rim='fff4c8',side=-1,shade=('3a2a5a',.06),wide=2.2,tall=1.5)
    for j,(vx,vy,w_,t0) in enumerate(((-.62,-1.25,.9,71.95),(-.95,-1.05,-1.2,72.25),(.55,-1.25,1.1,73.0),(.85,-1.0,-1.0,73.25))):   # boots fly off and land in the sand
        g=max(0,t-t0); land=1.15
        if t<t0: continue
        gg=min(g,land); x=W*V(.55,.55)+vx*S*.52*gg; y=gy+S*.02+S*(vy*gg+1.13*gg*gg*abs(vy)/1.18*.86)+S*.03*(j%2); a=w_*5*gg; X,Yy=cm.pt(x,y,1); P=dict(boot='c23434' if j<2 else '5a4a86',boot2='8a2030'); k=S*V(.0092,.0088)
        dyn(fr,X,Yy,S*.26,S*.26,lambda c:(c.rotate(a if g<land else (1.3 if j%2 else -.12)),c.scale(k,k),c.translate(0,-3),smooth(c,[(-3.4,-11),(3.0,-11),(3.0,-3),(7.2,-.6),(7.4,3),(-3.6,3)]),col(c,P['boot']),c.fill(),rrect(c,-3.9,-12.6,7.4,3.2,1.4),col(c,'fff4e4'),c.fill(),rrect(c,-3.8,2.2,11.2,1.5,.7),col(c,'2a1a2c'),c.fill()))
    return fr,e
# ---- 15 surfing the ironing board
def ironsurf(c,b,t,pm=HIM,pw=HER):
    s=math.sin(math.pi*b/2); c.save(); c.rotate(-.16+.05*s); c.move_to(-46,0); c.line_to(30,0); c.curve_to(44,0,54,-4,58,-8); c.curve_to(54,-10,40,-7,28,-6); c.line_to(-46,-6); c.close_path(); lin(c,0,-8,0,0,[(0,'fff0f0',1),(1,'c8a8c8',1)]); c.fill(); [(c.arc(-38+13*k,-3.6,1.7,0,7),col(c,'f4503f'),c.fill()) for k in range(6)]; c.move_to(-46,0); c.line_to(30,0); c.set_line_width(1.5); col(c,'7a7a9a'); c.stroke(); c.move_to(-20,0); c.line_to(6,12); c.move_to(10,0); c.line_to(-16,12); c.set_line_width(1.8); c.stroke()
    fig(c,'he',-20,1,pal=pm,hip=(-2,-40+2*s),lean=14,tilt=-6,hands=((-20,-70+5*s),(20,-62-5*s)),elb=(1,-1),knee=(-1,-1),feet=((-11,-8),(9,-8))); fig(c,'she',16,1,pal=pw,hip=(-1,-38-2*s),lean=12,tilt=-4,hands=((-17,-66-5*s),(24,-64+4*s)),elb=(1,-1),knee=(-1,-1),feet=((-9,-8),(9,-8)),hair=(-24,10+3*s),skirt=(-7,3)); c.restore()
def s_surf(t):
    fr=base(); e=M.level(t); q=prog(t,76.15,80.15); cm=Cam(1.03+.05*math.sin(t*1.1),fx=cx,fy=H*.5,dx=V(30,14)*(q-.5)); OV(fr,cm,t*1.5,'r',H*V(.62,.62),None,amp=52,bot=H*1.0,e=e); boil(fr,t); wx,wy,ww,wh=V((W*.055,H*.10,S*.30,S*.38),(W*.10,H*.165,S*.28,S*.34)); cm.put(fr,Y('r2',lambda:lay(lambda c:(rrect(c,wx-S*.05,wy-S*.05,ww+S*.1,wh+S*.13,8),col(c,'4d3f7c'),c.fill(),wframe(c,wx,wy,ww,wh)))),.5); wsnow(fr,cm,.5,wx+8,wy+8,ww*.94,wh*.86,t,34)
    X,Yy=cm.pt(wx+ww+S*V(.10,.10),wy+wh*.5,.5); dyn(fr,X,Yy,S*.14,wh*1.2,lambda c:(rrect(c,-S*.045,-wh*.5,S*.09,wh,S*.02),col(c,'fff6e8'),c.fill(),rrect(c,-S*.010,-wh*.40,S*.020,wh*.72,S*.01),col(c,'e4d8e0'),c.fill(),c.arc(0,wh*.36,S*.026,0,7),col(c,'3f7fe0'),c.fill(),c.rectangle(-S*.007,wh*.10+S*.01*math.sin(t*3),S*.014,wh*.28),c.fill(),[(c.rectangle(S*.016,-wh*.38+k*wh*.085,S*.016,3),col(c,'7a7a9a'),c.fill()) for k in range(8)])); text(fr,'-10°',font('punch',int(S*.060)),X+V(0,0),Yy-wh*.5-S*.075,'ffffff',shadow=.7)
    b=beat(t); by=S*.018*math.sin(t*2.2); breaker(fr,cm,1,W*V(.44,.36),H*V(.86,.86),S*V(.66,.62),t,reach=.8+.2*math.sin(t*1.6)); act(fr,cm,1,W*V(.66,.66),H*V(.765,.76)+by,S*V(.43,.46),lambda c:ironsurf(c,b,t),rim='fff6c8',side=1,shade=('0c3a6a',.05),wide=3.2); spray(fr,t,W*V(.52,.44),H*V(.78,.78),S*.20,60,sz=8); wav(fr,t*1.4,H*V(.80,.80),H*1.05,SEA[1:],30,4,300,seed=2,i0=1,sp=1.4); return fr,e
# ---- 16 no plane to catch
def s_plane(t):
    fr=base(); e=M.level(t); q=prog(t,80.15,83.35); cm=Cam(1.08,fx=cx,fy=H*.4,dx=V(90,40)*(q-.5),dy=-20*math.sin(q*3)); OV(fr,cm,t,'t',H*V(.70,.72),(W*V(.72,.70),H*V(.34,.34),S*.15),amp=40,bot=H*1.0,e=e); boil(fr,t); s=(t-80.15)/3.2
    P=lambda z:(W*(-.12+1.15*z),H*V(.52,.56)-S*.34*math.sin(z*2.6)-S*.14*math.sin(z*9)*(z>.3)*min(1,(z-.3)*4))
    for k in range(34):
        a=s-.016*k
        if k%2 and a>0: x,y=P(a); cv2.circle(fr,(int(x),int(y)),int(S*.006*(1-k/40)+1),bgr('ffffff'),-1,cv2.LINE_AA)
    x,y=P(s); x2,y2=P(s+.01); dyn(fr,x,y,S*.56,S*.56,lambda c:(c.rotate(math.atan2(y2-y,x2-x)),plane(c,S*.34)))
    b=beat(t); bb=S*.010*math.sin(t*1.5); X,Yy=cm.pt(W*V(.30,.34),H*V(.79,.80)+bb,1); u=S*.0029; dyn(fr,X,Yy-S*.1,S*.6,S*.62,lambda c:(c.translate(0,S*.1),c.rotate(.03*math.sin(t*1.3)),c.scale(u,u),boat(c,b,t,arms=1))); wav(fr,t,H*V(.785,.795),H*1.05,SEA[1:],26,4,300,seed=3,i0=1); return fr,e
# ---- 17 a can of paint and a welcome mat
def s_mat(t):
    fr=base(); e=M.level(t); q=prog(t,83.35,85.55); cm=Cam(1.14-.08*ez(q),fx=cx,fy=H*.55); cm.put(fr,Y('u0',lambda:lay(lambda c:(c.rectangle(-PX,-PY,LW,LH),lin(c,0,0,0,H,[(0,'35c3c8',1),(1,'0d6f9e',1)]),c.fill()))),.5); wav(fr,t,H*V(-.02,.0),H*1.02,('7fe3d6','35c3c8','149bb8','0d7fa6'),40,8,330); boil(fr,t); X,Yy=cm.pt(cx,H*V(.46,.52)+S*.012*math.sin(t*2),1); w,h=S*V(1.05,.86),S*V(.46,.44); a=.03*math.sin(t*1.7)
    def mt(c):
        c.rotate(a-.03); sk=.10*w
        for o,hh in ((18,'0a4a7c'),(0,'b87a42')): c.move_to(-w/2+sk,-h/2+o); c.line_to(w/2-sk,-h/2+o); c.line_to(w/2,h/2+o); c.line_to(-w/2,h/2+o); c.close_path(); col(c,hh,.5 if o else 1); c.fill()
        r=np.random.default_rng(2); [(lambda x,y:(c.move_to(x,y),c.line_to(x+r.uniform(-3,3),y-7),c.set_line_width(2.5),col(c,('d9985a','9a6030','e8b070')[r.integers(3)],.7),c.stroke()))(r.uniform(-.45,.45)*w,r.uniform(-.47,.49)*h) for _ in range(900)]; c.move_to(-w*.40+sk*.5,-h*.38); c.line_to(w*.40-sk*.5,-h*.38); c.line_to(w*.44,h*.38); c.line_to(-w*.44,h*.38); c.close_path(); c.set_line_width(7); col(c,'2c3a66'); c.stroke()
    dyn(fr,X,Yy,w*1.2,h*1.7,mt,z=cm.z); text(fr,'WELCOME',font('punch',int(S*V(.165,.135)*cm.z)),X,Yy-S*.02,'2c3a66',shadow=0); cxn=X+w*.20; dyn(fr,cxn,Yy-h*.18,S*.6,S*.8,lambda c:(c.translate(0,S*.08),shade(c,S*.15,.4,'3a1a10'),c.rotate(a*1.5),pcan(c,S*.24))); foam=[(X+(w*.55)*math.cos(z)*(1+.02*math.sin(t*5+z*7)),Yy+h*.60*math.sin(z)+h*.05) for z in np.linspace(.25,2.9,26)]; [cv2.circle(fr,(int(x),int(y)),int(S*.010*(1.2+math.sin(k*3+t*4))+3),bgr(FOAM),-1,cv2.LINE_AA) for k,(x,y) in enumerate(foam)]; return fr,e
# ---- 18 the building with one wall missing
def s_cut(t):
    fr=base(); e=M.level(t); q=prog(t,85.55,92.75); cm=Cam(1.0+.42*ez(q),fx=cx,fy=H*V(.44,.47)); cm.put(fr,Y('v0',lambda:sky(WN)),.05); cm.put(fr,Y('v1',lambda:lay(lambda c:city(c,H*V(.86,.80),15,'141c48','26336a',('ffcf7a','9fc0ff'),hmin=120,hmax=V(460,700),lit=.25))),.35)
    bw,bh=S*V(1.12,.94),S*V(.78,1.02); x0=cx-bw/2; gy=H*V(.86,.80); yt=gy-bh; fh=bh/3; mw=bw*.5
    R=[(x0,yt+fh,bw*.25,0),(x0+bw*.25,yt+fh,mw,9),(x0+bw*.75,yt+fh,bw*.25,1),(x0,yt,bw*.375,2),(x0+bw*.375,yt,bw*.625,3),(x0,yt+2*fh,bw*.60,4),(x0+bw*.60,yt+2*fh,bw*.40,5)]; g=10
    def bld(c):
        snowbank(c,gy-S*.01,6,3,'dfe8ff','6f80b8'); bricks(c,x0-26,yt-30,x0+bw+26,gy,'5a3f68','40294e',4); rrect(c,x0-46,yt-62,bw+92,44,20); col(c,'f2f6ff'); c.fill()
        for (x,y,w,k) in R:
            if k==9: continue
            wl,fl_=(('5c6ea8','3a4880'),('8a5a7a','5e3a5a'),('a8765a','744c44'),('4f7a86','34566a'),('9a8a5a','6a5c44'),('6a5a9a','463a70'))[k]; lit=k in (1,4,2); c.rectangle(x+g/2,y+g/2,w-g,fh-g); lin(c,0,y,0,y+fh,[(0,mix(wl,'0c1030',.0 if lit else .6),1),(1,mix(fl_,'0c1030',.0 if lit else .6),1)]); c.fill(); c.rectangle(x+g/2,y+fh-g/2-fh*.07,w-g,fh*.07); col(c,mix('6a4438','0c1030',.0 if lit else .5)); c.fill()
            if k in (4,2): c.save(); c.translate(x+w*.30,y+fh-g/2-fh*.06); sofa(c,fh*.62,'d9765a','a84a40','f0a080',back=False); c.restore()
            if k in (3,5): rrect(c,x+w*.15,y+fh*.60,w*.6,fh*.28,8); col(c,'2a3a68'); c.fill(); rrect(c,x+w*.15,y+fh*.55,w*.16,fh*.12,6); col(c,'aab8e0'); c.fill()
            if k in (1,0): rrect(c,x+w*.2,y+fh*.35,w*.5,fh*.56,5); col(c,mix(fl_,'000018',.35)); c.fill()
            if lit: c.move_to(x+w*.78,y+g/2); c.line_to(x+w*.78,y+fh*.2); c.set_line_width(3); col(c,'201838'); c.stroke(); poly(c,[(x+w*.78-fh*.10,y+fh*.30),(x+w*.78+fh*.10,y+fh*.30),(x+w*.78+fh*.05,y+fh*.18),(x+w*.78-fh*.05,y+fh*.18)],'ffd98f')
    cm.put(fr,Y('v2',lambda:lay(bld)),1)
    for (x,y,w,k) in R:
        if k in (1,4,2): X,Yy=cm.pt(x+w*.78,y+fh*.32,1); glow(fr,X,Yy,int(fh*.85*cm.z),WARM,.40)
    x,y,w,_=R[1]; X,Yy=cm.pt(x+g/2,y+g/2,1); z=cm.z; inset(fr,mini((w-g)*z,(fh-g)*z,t,.50,(.78,.25,.13),amp=.12),X,Yy); b=beat(t); dyn(fr,X+w*z*.16,Yy+fh*z*.94,fh*z,fh*z*1.9,lambda c:bpalm(c,fh*z*.60,.12*math.sin(t*2))); mr=fh*.10*z; dyn(fr,X+w*z*.56,Yy+fh*z*.22,mr*2.6,mr*2.6,lambda c:(c.rotate(.1*math.sin(t*1.7)),cmoon(c,mr,0,False))); act(fr,cm,1,x+w*.46,y+fh*.93,fh*.66,lambda c:dance(c,b,11,True,HIM,HER),rim='fff4c0',side=1); xg,yg=cm.pt(x+w/2,y+fh/2,1); glow(fr,xg,yg,int(w*.95*z),'35d3d0',.30+.14*e)
    for k in range(5): a=(t*.5+k*.2)%1; dyn(fr,X+w*z*(.2+.15*k),Yy+fh*z*(.95+.45*a),20,40,lambda c:(c.move_to(0,-10*z),c.curve_to(8*z,4*z,5*z,10*z,0,10*z),c.curve_to(-5*z,10*z,-8*z,4*z,0,-10*z),col(c,'7fe3d6',1-a),c.fill()))
    snow(fr,t,170,wind=30); return fr,e
# ---- 19 Mrs. Moore
MOORE=dict(top='b98ae8',top2='8a5cc0',leg='d9a88a',leg2='bb8a70',hair='e8e4f0',skin='e0b090')
def s_moore(t):
    fr=base(); e=M.level(t); q=prog(t,92.75,97.2); wx=W*V(.43,.40); k=ez(prog(t,94.5,96.1)); cm=Cam(1.06,fx=cx,fy=H*.6,dx=S*V(.16,.16)*(k-.5)*1.0); fl=H*V(.80,.79); OV(fr,cm,t,'w',H*V(.52,.55),(W*V(.80,.78),H*V(.33,.36),S*.10),amp=34,bot=H*V(.74,.74),e=e)
    cm.put(fr,Y('w1',lambda:lay(lambda c:snowbank(c,fl-S*.05,S*.006,7,'ffe9b8','d9a060','fff8e0'))),1); boil(fr,t,a=5); dh=S*V(.66,.74); ww=S*.045
    def hall(c):
        c.rectangle(-PX,-PY,wx+PX,LH); lin(c,0,0,0,fl,[(0,'2c2a58',1),(1,'6a567e',1)]); c.fill(); c.rectangle(-PX,fl-S*.26,wx+PX,S*.26); col(c,'4a3c6a'); c.fill(); c.rectangle(-PX,fl-S*.27,wx+PX,S*.014); col(c,'d9cbe0'); c.fill(); c.rectangle(-PX,fl,wx+PX,LH); lin(c,0,fl,0,H,[(0,'8a5a64',1),(1,'2a1838',1)]); c.fill(); rrect(c,W*V(.06,.02),H*V(.24,.30),S*.20,S*.13,6); col(c,'fff3dc'); c.fill()
        for a,w_ in ((wx,ww),): c.rectangle(a,-PY,w_,fl-dh+PY); c.rectangle(a,fl,w_,LH); col(c,'1c1838'); c.fill(); c.rectangle(a-8,fl-dh-14,w_+16,14); col(c,'e4d4dc'); c.fill()
    cm.put(fr,Y('w2',lambda:lay(hall)),1); X0,Y0=cm.pt(W*V(.06,.02)+S*.10,H*V(.24,.30),1); text(fr,'FLOOR 3',font('punch',int(S*.050)),X0,Y0+S*.032,'4d3f7c',shadow=0); lx,ly=cm.pt(W*V(.22,.16),0,1); glow(fr,lx,ly,int(S*.7),WARM,.42)
    op=ez(prog(t,94.35,94.85)); xx,yy=cm.pt(wx+ww*.5,fl,1); dw=S*.40*math.sin(op*1.25)+ww*.5; s,c=surf(W,H); poly(c,[(xx-ww*.25,yy-dh),(xx+dw,yy-dh+S*.03*op),(xx+dw,yy+S*.03*op),(xx-ww*.25,yy)],'3c6a8e'); op>.5 and (c.arc(xx+dw*.88,yy-dh*.48,S*.016,0,7),col(c,'f0c868'),c.fill()); s.flush(); comp(fr,np.frombuffer(s.get_data(),np.uint8).reshape(H,-1,4)[:,:W].copy()); op>.1 and addpoly(fr,[(xx,yy-dh),(xx,yy),(xx-S*.55*op,yy+S*.10),(xx-S*.35*op,yy-dh*.9)],'5fe0dc',.35*op,12)
    wlk=0<k<1; ph=t*2.4; a=math.sin(math.pi*ph)*wlk; x=(wx-S*.14)+(S*V(.72,.52))*k; kn=math.sin(t*17)*(92.9<t<94.3); up=ez(prog(t,95.9,96.4)); b=beat(t); bn=abs(math.sin(math.pi*b))*up
    act(fr,cm,1,x,fl+S*.015,S*V(.50,.52),lambda c:(shade(c,24,.45,'2a1018'),fig(c,'she',0,1,pal=MOORE,jacket='c9a4f0',hip=(0,-45-3*bn),lean=3-3*up,tilt=4*math.sin(t*3),hands=((-3-9*a*(1-up)-9*up,-46-56*up-3*bn),(13+1.6*kn+3*up,-65+17*min(1,k*3)*(1-up)-38*up+3*bn)),elb=(1 if up>.5 else -1,-1),knee=(-1,-1),feet=((-3-9*a,-1.5-max(0,-a)*4-3*bn),(4+9*a,-1.5-max(0,a)*4-3*bn)),hair=(-1,3),skirt=(2*a,2)),c.arc(-5.6+1.2*(1-up),-95,4.6,0,7),col(c,MOORE['hair']),c.fill(),k<.5 and paintspots(c,((8+9*a,-1.2,2.2),(-1-9*a,-1.2,2.2)),'f4a0c0')),rim='fff0c0',side=1,shade=('1a1a48',.22*(1-k)))
    if kn: [cv2.line(fr,(int(xx-S*.015+S*.02*math.cos(z)*0),int(yy-S*.37)),(int(xx-S*.05*math.cos(z)-S*.03),int(yy-S*.37-S*.06*math.sin(z))),bgr('ffe29a'),4,cv2.LINE_AA) for z in (-.9,0,.9) if kn>.2]
    return fr,e
# ---- 20 the desk lamp is the sun
PAR=[('he',dict(HIM,top='5f8ae0',top2='3a5fb0',hair='2a1a20')),('she',dict(HER,top='ffd23f',top2='d9a020',hair='5a3020',skin='8a5a44',leg='8a5a44',leg2='6f4636')),('he',HIM),('she',HER),('she',MOORE),('he',dict(HIM,top='4fbf7a',top2='2f8f58',hair='c8c0cc',skin='e0b090',leg='7a5a4a',leg2='5c4238')),('she',dict(HER,top='f48ac0',top2='c85a96',hair='1a1218'))]
EXT=[PAR[0],PAR[1],PAR[5],PAR[6],('he',dict(HIM,top='f07a5a',top2='b84a3a',skin='8a5a44',leg='4a4458',leg2='343044')),('she',dict(HER,top='5fc8c0',top2='3a948e',hair='1a1218')),('he',dict(HIM,top='d8d0f0',top2='a89cc8',hair='6a4028',skin='d8a07e'))]
def party(fr,cm,t,y,h,x0,x1,n,d=1,rim='fff0b0',side=1,sh=(None,0),b=None,off=0,PAR=PAR):
    b=beat(t) if b is None else b
    for j in range(n):
        w_,P=PAR[(j+off)%len(PAR)]; x=x0+(x1-x0)*(j+.5)/n; s=math.sin(math.pi*b+j*1.9*0); z=math.sin(math.pi*b/2+j*2.1); j_=-abs(s)*3; f=(0,1,0,-1)[(j+int(b/8))%4]
        H_=((-17-2*z,-102+5*z),(17-2*z,-102-5*z)) if f==0 else ((f*(17+2*z),-99+4*z),(f*23,-80-8*z)); act(fr,cm,d,x,y+S*.014*((j*37)%3),h*(.94+.06*((j*53)%3)),lambda c:(shade(c,20,.35,'5a3020'),fig(c,w_,0,f,pal=P,hip=(2*z,-46+j_),tilt=6*z,lean=3*z,hands=H_,jacket=('c9a4f0' if P is MOORE else None),elb=(-1,1) if f==0 else (f,f),knee=(-1,1) if f==0 else (-f,-f),feet=((-5-1.5*z,-1.5-max(0,z)*5),(5-1.5*z,-1.5-max(0,-z)*5)),hair=(4*z,24 if P is not MOORE else 4),skirt=(3*z,3))),rim=rim,side=side,shade=sh if sh[0] else None,k=.85,wide=1.5)
def s_party(t):
    fr=base(); e=M.level(t); q=prog(t,97.2,101.65); cm=Cam(1.0+.10*ez(q)+.012*M.kick(t),fx=cx,fy=H*.6,dx=12-24*q); OV(fr,cm,t,'x',H*V(.55,.56),None,[(0,'d9684a'),(.3,'ff9a5a'),(.55,'ffd08a'),(.66,'fff0c2'),(1,'ffe0a0')],cols=('ffd9a0','7fd8c8','35b8c0','149bb8','0d6f9e'),amp=34,bot=H*V(.72,.72),e=e,clt=('e0805a','f8a870','ffd8a0','fff4d8'))
    ls=S*V(.72,.76); lx,ly=W*V(.74,.86),H*V(.80,.77); bx,by=cm.pt(lx-ls*.34,ly-ls*.78,.8); glow(fr,bx,by,int(S*.9),'ffe27a',.26+.08*e); cm.put(fr,Y('x1',lambda:lay(lambda c:(snowbank(c,H*V(.70,.70),S*.006,7,'ffe2a0','c98850','fff8e0'),c.save(),c.translate(lx,ly),desklamp(c,ls),c.restore()))),.8); addpoly(fr,[(bx-ls*.14,by+ls*.02),(bx+ls*.13,by+ls*.10),(bx+ls*.42,H*.92),(bx-ls*.95,H*.92)],'ffdf80',.24+.06*e,14); cv2.circle(fr,(int(bx),int(by)),int(ls*.105),bgr('fffbe0'),-1,cv2.LINE_AA); glow(fr,bx,by,int(ls*.34),'fff6c0',.45); boil(fr,t,a=5)
    party(fr,cm,t,H*V(.765,.745),S*V(.30,.32),W*V(.02,-.04),W*V(.98,1.04),V(9,6),d=.9,side=1,PAR=EXT,off=3,sh=('5a2a4a',.30)); party(fr,cm,t,H*V(.815,.80),S*V(.40,.42),W*V(.08,.0),W*V(.80,1.0),V(5,4),side=1,off=0); motes(fr,t,20,'fff0b0',size=4,a=.7,y0=.2,y1=.8); return fr,e
# ---- 21 under water in our own front room (follow card)
def s_under(t):
    fr=base(); e=M.level(t); q=prog(t,101.65,109.45); cm=Cam(1.0+.14*ez(q)+.012*M.kick(t),fx=cx,fy=H*.55,dx=V(36,18)*(q-.5),dy=-S*.03*(q-.5)); cm.put(fr,Y('y0',lambda:sky([(0,'5fe0d8'),(.25,'22aac4'),(.65,'0f6a9c'),(1,'0a3a70')])),.04); fl=H*V(.84,.84)
    for k in range(6): x=W*(.05+.19*k)+S*.06*math.sin(t*.5+k); w=S*(.05+.03*math.sin(t*.8+k*2)); addpoly(fr,[(x,-10),(x+w*1.6,-10),(x+w*3.2+S*.34,H),(x+S*.22,H)],'bffff4',.13+.05*math.sin(t*1.1+k),12)
    wx,wy,ww,wh=V((W*.72,H*.26,S*.28,S*.36),(W*.62,H*.27,S*.28,S*.34))
    def bg(c):
        wframe(c,wx,wy,ww,wh); c.rectangle(-PX,fl,LW,LH); lin(c,0,fl,0,H+PY,[(0,'2c6a90',1),(1,'0a2a58',1)]); c.fill(); [(c.move_to(cx+k*S*.13,fl),c.line_to(cx+k*S*.36,H+PY),c.set_line_width(2.5),col(c,'0a2a58',.5),c.stroke()) for k in range(-10,11)]; c.rectangle(-PX,fl-S*.03,LW,S*.03); col(c,'8fd0e0',.6); c.fill()
    cm.put(fr,Y('y1',lambda:lay(bg)),.7); wsnow(fr,cm,.7,wx+8,wy+8,ww*.94,wh*.86,t); r=np.random.default_rng(11)
    def weed(c,x,h,ph,hh): 
        for k in range(5): a=(k-2)*.16; c.move_to(x,0); c.curve_to(x+h*a*.4,-h*.35,x+h*a+h*.14*math.sin(ph+k),-h*.7,x+h*a*1.3+h*.22*math.sin(ph+k*.7),-h*(1-.07*abs(k-2))); c.set_line_width(h*.06); col(c,(hh,mix(hh,'ffffff',.2))[k%2]); c.stroke()
    for x,h,hh in ((V(.05,.03),.34,'f46a5a'),(V(.30,.34),.18,'ffb52e'),(V(.95,.97),.30,'47b866')): X,Yy=cm.pt(W*x,fl+S*.03,.9); dyn(fr,X,Yy,S*.5,S*.9,lambda c:weed(c,0,S*h,t*1.6+x*9,hh))
    for k in range(V(16,13)):   # a school of brush-stroke fish swims through on the beat
        u,v,w,p=r.random(4); g=(u+t*(.055+.05*w))%1; sg=1 if k%4 else -1; x=W*(-.15+1.3*g) if sg>0 else W*(1.15-1.3*g); y=H*(.20+.58*v)+S*.03*math.sin(t*1.7+p*9); l=S*(.07+.09*w); X,Yy=cm.pt(x,y,.6+.5*w); dyn(fr,X,Yy,l*1.5,l*1.1,lambda c:(c.scale(sg,1),paintfish(c,l,('f46a5a','ffd23f','ff9a5a','f48ac0','bff4e8')[k%5],t*(7+3*w)+p*6)))
    s=math.sin(t*1.2); X,Yy=cm.pt(W*V(.44,.46),H*V(.60,.60)+S*.02*s,1); u=S*.0046*cm.z; kk=math.sin(t*4.2)
    dyn(fr,X,Yy,S*1.5,S*1.0,lambda c:(c.scale(u,u),c.save(),c.translate(-30,30),c.rotate(.5+.04*s),fig(c,'he',0,1,pal=HIM,lean=8,tilt=-10,hands=((16,-54-3*s),(15,-105+3*s)),elb=(-1,1),knee=(-1,-1),feet=((-16-5*kk,-3),(-10+5*kk,0))),c.restore(),c.save(),c.translate(34,30),c.rotate(-.45-.04*s),fig(c,'she',0,-1,pal=HER,lean=-8,tilt=10,hands=((-15,-103-3*s),(-16,-54+3*s)),elb=(-1,1),knee=(1,1),feet=((14+5*kk,-3),(9-5*kk,0)),hair=(16,8-4*s),skirt=(6,5)),c.restore()),z=1)
    for k in range(34): u_,v,w,p=r.random(4); g=(v+t*(.10+.12*w))%1; x=W*u_+S*.02*math.sin(t*2+p*9); y=H*(1.05-1.15*g); rr=S*(.004+.010*w); cv2.circle(fr,(int(x*16),int(y*16)),int(rr*16),bgr('d8fff8'),2,cv2.LINE_AA,4); cv2.circle(fr,(int(x-rr*.35),int(y-rr*.35)),max(1,int(rr*.25)),(255,255,255),-1,cv2.LINE_AA)
    Xs,Ys=cm.pt(W*V(.60,.62),fl+S*.035,1); dyn(fr,Xs,Ys,S*.6,S*.5,lambda c:(c.rotate(.02*s),sofa(c,S*.42,back=False))) if VERT else None
    return fr,e
# ---- 22 one day, the real one
def s_real(t):
    fr=base(); e=M.level(t); q=prog(t,109.45,117.35); cm=Cam(1.0+.10*ez(q),fx=cx,fy=H*.55); hy=H*V(.52,.54); cm.put(fr,Y('A0',lambda:sky([(0,'4a6a98'),(.3,'8f9fb8'),(.44,'e8b89a'),(.53,'ffd9a0'),(1,'ffd9a0')])),.04); sx,sy=cm.pt(cx,hy-S*.035-S*.03*q,.08); glow(fr,sx,sy,int(S*.75),'ffc07a',.55); cv2.circle(fr,(int(sx),int(sy)),int(S*.060),bgr('fff2cc'),-1,cv2.LINE_AA); cm.put(fr,Y('A1',lambda:over(cloud(W*.16,hy-S*.07,W*.56,S*.13,71,tones=('6f7f9c','a89aa8','f0b898','ffe4b8')),cloud(W*.90,hy-S*.10,W*.5,S*.11,73,tones=('6f7f9c','a89aa8','f0b898','ffe4b8')))),.12,ox=t*2%60)
    x,y=cm.pt(0,hy,.3); wav(fr,t,y,H*V(.74,.72),('e0b8a0','8fa8b0','4f8a9c','2f6c84'),14,6,420,sp=.55,foam='fff0dc'); glitter(fr,t,sx,y+4,H*.72,S*.03,S*.16,'ffe2a8',150,.9)
    cm.put(fr,Y('A2',lambda:lay(lambda c:(snowbank(c,H*V(.72,.70),S*.006,9,'c8a07c','4e3a48','ffe0b8'),))),.9)
    for k in range(2): g=((t*.16+k*.5)%1); yy=H*V(.72,.70)+S*.075*math.sin(math.pi*g); o=[(W*j/24,yy+S*.012*math.sin(j*.7+k*2)) for j in range(25)]; cv2.polylines(fr,[P16(o)],False,bgr(mix('c8a07c','fff6e4',1-g*.8)),int(3+6*(1-g)),cv2.LINE_AA,4)
    s=math.sin(t*.9); g=ez(prog(t,112.8,113.9))*(1-ez(prog(t,116.2,117.2))); act(fr,cm,1,cx,H*V(.805,.80),S*V(.60,.56),lambda c:(shade(c,46,.45,'2a1a28'),seat2(c,'he',-12,6+2*s,HIM),seat2(c,'she',12,-7+2*s,HER,hnd=((-10,-8),(12-5*g,-8-34*g)))),rim='ffdca0',side=1,shade=('3a3a5a',.30),k=1,wide=2.4,tall=1.4); return fr,e
def seat2(c,w_,x,tl,P,hnd=None):
    if w_=='he': smooth(c,[(x-13,4),(x-12,-6),(x-7,-9),(x+7,-9),(x+12,-6),(x+13,4)]); col(c,P['leg']); c.fill()
    else: smooth(c,[(x-18,4),(x-14,-5),(x-5,-11),(x+5,-11),(x+14,-5),(x+18,4)]); col(c,P['top']); c.fill()
    sg=1 if w_=='he' else -1; fig(c,w_,x,0,hip=(0,-3),lean=sg*4,tilt=tl,hands=hnd or (((-15,-3),(9,-6)) if w_=='he' else ((-9,-6),(15,-3))),hair=(2,25),legs=False,skirt=(0,-16),pal=P)
# ---- 23 but the one on our wall
def s_wall(t):
    fr=base(); e=M.level(t); q=prog(t,117.35,125.5); cm=Cam(1.0+.16*ez(q),fx=cx,fy=H*V(.48,.50)); fl=H*V(.74,.74); k=ez(prog(t,122.6,125.2)); x0,x1,y0=W*V(.17,-.02),W*V(.83,1.02),H*V(.075,.26); wx=W*V(.030,.06)
    def bg(c): room(c,fl,'6a6a94','a89ab8','b08a80','4a3448'); not VERT and (wframe(c,wx,H*.20,S*.19,S*.30),radiator(c,wx,fl-S*.045,S*.20,S*.15))
    cm.put(fr,Y('B0',lambda:lay(bg)),.8); not VERT and wsnow(fr,cm,.8,wx+4,H*.20+6,S*.18,S*.26,t,18); sp=.15+1.0*k; tt=117.35*.0+(t-117.35)*.18+max(0,t-122.6)**2*.18
    o=base(); OV(o,cm,tt,'B',H*V(.47,.53),(W*V(.66,.70),H*V(.24,.36),S*.080),amp=30+18*k,bot=H*.80); boil(o,tt if k<.2 else t,a=10); g=cv2.cvtColor(cv2.cvtColor(o,cv2.COLOR_BGR2GRAY),cv2.COLOR_GRAY2BGR); o=cv2.addWeighted(o,.66+.34*k,g,.34*(1-k),8*(1-k)); fr=through(fr,o,warpm(cm,Y('Bm',lambda:ragged(x0,y0,x1,fl-S*.04,9,V(.035,.02))),.8))
    r=S*.085; X,Yy=cm.pt(W*V(.37,.34),H*V(.25,.36),.9); dyn(fr,X,Yy,r*3,H*1.9,lambda c:(c.rotate(.03*math.sin(t*1.3)),cmoon(c,r,2))); X,Yy=cm.pt(W*V(.735,.80),fl+S*.075,1); dyn(fr,X,Yy,S*.5,S*1.2,lambda c:bpalm(c,S*.42,.04*math.sin(t*1.2)+.04)); X,Yy=cm.pt(W*V(.27,.17),fl+S*.10,1); dyn(fr,X,Yy,S*.24,S*.4,lambda c:(shade(c,S*.08,.4,'2a1828'),pcan(c,S*.11)))
    s=math.sin(t*.9); act(fr,cm,1,cx,fl+S*V(.085,.10),S*V(.60,.60),lambda c:(shade(c,46,.45,'2a1828'),seat2(c,'he',-11,9+2*s,HIM),seat2(c,'she',11,-12+2*s,HER,hnd=((-9,-6),(13,-4)))),rim=mix('ffffff','fff0a0',k),side=-1,shade=('3a3060',.16*(1-k)),k=.9,wide=2.4,tall=1.4); k>.1 and motes(fr,t,18,'dffff8',size=4,a=.7*k,y0=.2,y1=.8); glow(fr,W*.05,H*.3,int(S*.6),'dfe8ff',.22*(1-k)); return fr,e
# ---- 24 it pours out of the window
def s_burst(t):
    fr=base(); e=M.level(t); q=prog(t,125.35,128.6); cm=Cam(1.14-.12*ez(q)+.015*M.kick(t),fx=W*V(.45,.5),fy=H*.5); gy=H*V(.82,.83); bx=W*V(.52,.60); cm.put(fr,Y('C0',lambda:sky(WN)),.05); cm.put(fr,Y('C1',lambda:lay(lambda c:gables(c,gy,18,S*.26,S*.36,S*.30,S*.52,('3a2f66','2f3a70','4a3568'),'141a40','dfe8ff',('ffd98f','ffc06a')))),.5); w,h=S*.30,S*.32; x,y=bx-S*V(.46,.50),H*V(.21,.245)
    ws=[(bx-S*(.46+.46*i)+S*.04,H*V(.21,.245)+j*S*.44,S*.20,S*.27) for i in range(0,5) for j in range(-1,4) if (i,j)!=(0,0)]
    cm.put(fr,Y('C2',lambda:lay(lambda c:(facade('C',c,ws,-PX,bx,gy+S*.02,5,'6a4470','4c2f58'),c.rectangle(bx,-PY,S*.03,gy+PY),col(c,'32204a'),c.fill(),bwin(c,x,y,w,h),snowbank(c,gy,S*.01,3,'dfe8ff','5a6cae')))),.9)
    X,Yy=cm.pt(x,y,.9); z=1+(cm.z-1)*.9; inset(fr,mini(w*z,h*z,t*1.5,.42,(.75,.18,.12),amp=.12),X,Yy); glow(fr,X+w*z/2,Yy+h*z/2,int(S*.6),'35d3d0',.5); g=1  # the ocean leaves the building
    A=cm.pt(x+w*.52,y+h*.72,.9); E=cm.pt(W*V(1.10,.94),gy+S*.10,.9); P=bz(A,(A[0]+S*V(.40,.34),A[1]-S*V(.16,.10)),(A[0]+S*V(.52,.42),A[1]+S*V(.26,.55)),E,26); up=[];dn=[]; TN=[]
    for i,(a,b) in enumerate(P):
        p=P[min(i+1,26)]; o=P[max(0,i-1)]; d=math.hypot(p[0]-o[0],p[1]-o[1]) or 1; n=((p[1]-o[1])/d,-(p[0]-o[0])/d); s_=i/26; hw=S*(.10+.20*s_**1.2)*(1+.05*math.sin(i*.9-t*9)); up.append((a+n[0]*hw,b+n[1]*hw)); dn.append((a-n[0]*hw,b-n[1]*hw)); TN.append((n,hw))
    s,c=surf(W,H); c.move_to(*up[0]); [c.line_to(*p) for p in up[1:]+dn[::-1]]; c.close_path(); lin(c,A[0],A[1],E[0],E[1],[(0,'7fe3d6',1),(.4,'2fb8c4',1),(1,'0f7fa8',1)]); c.fill()
    for j in range(9):
        k=(j+.5)/9*2-1
        for m in range(3): st=int((t*26+m*11+j*5)%33)-5; idx=[i for i in range(st,st+8) if 0<=i<=26]; len(idx)>2 and (c.move_to(P[idx[0]][0]+TN[idx[0]][0][0]*TN[idx[0]][1]*k*.9,P[idx[0]][1]+TN[idx[0]][0][1]*TN[idx[0]][1]*k*.9),[c.line_to(P[i][0]+TN[i][0][0]*TN[i][1]*k*.9,P[i][1]+TN[i][0][1]*TN[i][1]*k*.9) for i in idx[1:]],c.set_line_width(S*.008),col(c,(FOAM,'bff4ec','0d6f9e')[(j+m)%3],.75),c.stroke())
    r=np.random.default_rng(4); col(c,FOAM)
    for i in range(27):
        for q_ in (up[i],dn[i]):
            for _ in range(2): a,b,z_=r.random(3); c.arc(q_[0]+(a-.5)*S*.03,q_[1]+(b-.5)*S*.03,S*(.006+.020*z_*(.4+i/26))*(1+.2*math.sin(t*9+i+a*8)),0,7); c.fill()
    s.flush(); comp(fr,np.frombuffer(s.get_data(),np.uint8).reshape(H,-1,4)[:,:W].copy()); cm.put(fr,Y('C4',lambda:lay(lambda c:[(c.save(),c.translate(W*a,gy+S*b),snowcar(c,S*w_,h1,h2),c.restore()) for a,b,w_,h1,h2 in ((V(.10,-.02),.05,.34,'d9604a','9a3040'),)])),1)
    ss=V(.30,.33)+V(.34,.20)*ez(prog(t,125.0,129.2))+.02*math.sin(t*3); i=int(ss*26); p,nn=P[i],TN[i]; ang=math.atan2(P[i+1][1]-P[i-1][1],P[i+1][0]-P[i-1][0])*.50; u=S*V(.0030,.0033); b=beat(t); dyn(fr,p[0]+nn[0][0]*nn[1]*.72,p[1]+nn[0][1]*nn[1]*.72,S*.9,S*.9,lambda c:(c.rotate(ang),c.scale(u,u),boat(c,b,t,arms=1))); spray(fr,t,p[0],p[1]-S*.02,S*.14,34,sz=7)
    wav(fr,t,gy+S*.035,H*1.05,SEA[1:],36,4,280,seed=2,i0=1,sp=1.5); spray(fr,t,E[0]-S*.05,gy+S*.06,S*.26,90,sz=10,seed=8); snow(fr,t,150,wind=30); return fr,e
# ---- 25 moon over the flooded town, whale
def s_moon2(t):
    fr=base(); e=M.level(t); q=prog(t,128.6,130.95); cm=Cam(1.02+.08*q,fx=cx,fy=H*.5); cm.put(fr,Y('D0',lambda:sky(WN)),.05); cm.put(fr,Y('D0s',lambda:stars(400,12,.7,milky=True)),.05); R=S*V(.20,.32); X,Yy=cm.pt(W*V(.70,.50),H*V(.27,.27),.3); glow(fr,X,Yy,int(R*2.6),'ffe2a0',.55); dyn(fr,X,Yy,R*2.6,H*2,lambda c:(c.rotate(.05*math.sin(t*2)),cmoon(c,R,2))); cm.put(fr,Y('D1',lambda:lay(lambda c:gables(c,H*V(.84,.84),28,S*.24,S*.34,S*.20,S*.34,('3a2f66','2f3a70','4a3568'),'141a40','eef4ff',('7fe3d6','ffd98f','5fe0dc')))),.6)
    g=(t-128.45)/2.55; x=W*V(.36,.42)+S*V(.80,.60)*(g-.5); y=H*V(.90,.88)-S*V(.56,.62)*math.sin(math.pi*min(1,max(0,g))); Xw,Yw=cm.pt(x,y,.9); dyn(fr,Xw,Yw,S*.95,S*.95,lambda c:(c.rotate(-.80+1.7*g),whale(c,S*.66,ph=t*5))); spray(fr,t,Xw,H*V(.84,.84),S*.20,60,sz=8); spray(fr,t,Xw-S*.10,Yw+S*.16,S*.12,24,sz=6,seed=9,up=-.3); wav(fr,t,H*V(.80,.80),H*1.05,('35c3c8','149bb8','0d6f9e','0a4a7c'),46,5,280,i0=0,sp=1.4); snow(fr,t,120,wind=30); return fr,e
# ---- 26 the whole street, barefoot
def s_street(t):
    fr=base(); e=M.level(t); q=prog(t,130.95,133.0); cm=Cam(1.10-.06*q+.02*M.kick(t),fx=cx,fy=H*.7); gy=H*V(.70,.72); cm.put(fr,Y('E0',lambda:sky(WN)),.05); cm.put(fr,Y('E1',lambda:lay(lambda c:gables(c,gy,38,S*.30,S*.42,S*.34,S*V(.52,.80),('4a3568','3a4480','5a3a62'),'141a40','eef4ff',('ffd98f','ffc06a','7fe3d6')))),.5); bp=swag(-S*.1,H*V(.16,.22),W+S*.1,H*V(.16,.22),S*.10,V(20,12)); cm.put(fr,Y('E2',lambda:lay(lambda c:wire(c,bp))),.7); bulbs(fr,cm,.7,bp,t,r=.010,e=e); wav(fr,t,gy,H*1.05,SEA,26,5,260,sp=1.2); glow(fr,cx,gy,int(S*.9),'35d3d0',.22)
    party(fr,cm,t,H*V(.775,.765),S*V(.30,.30),W*V(.0,-.05),W*V(1.0,1.05),V(10,6),d=.9,PAR=EXT,off=4,rim='ffe0a0',sh=('1a2a5a',.25)); wav(fr,t,H*V(.775,.765),H*1.05,SEA[1:],20,4,260,seed=5,i0=1); party(fr,cm,t,H*V(.84,.835),S*V(.44,.46),W*V(.10,-.02),W*V(.90,1.02),V(6,4),off=1,rim='ffe0a0'); wav(fr,t,H*V(.83,.825),H*1.05,SEA[1:],26,4,300,seed=2,i0=1,sp=1.4); spray(fr,t,W*.3,H*.84,S*.2,50,sz=8); spray(fr,t,W*.72,H*.84,S*.2,50,sz=8,seed=12); snow(fr,t,170,wind=30); return fr,e
# ---- 27 past the parked cars
def s_ride(t):
    fr=base(); e=M.level(t); q=prog(t,133.0,135.1); cm=Cam(1.06,fx=cx,fy=H*.6,dx=0); gy=H*V(.72,.74); cm.put(fr,Y('F0',lambda:sky(WN)),.05); im=Y('F1',lambda:lay(lambda c:gables(c,gy,48,S*.28,S*.40,S*.34,S*V(.52,.78),('4a3568','3a4480','5a3a62'),'141a40','eef4ff',('ffd98f','ffc06a')))); ox=-int(q*S*.34); cm.put(fr,im,.5,ox=ox); wav(fr,t,gy,H*1.05,SEA,34,5,260,sp=2.4)
    for k in range(4): x=W*1.25-((t-132.6)*S*.95+k*S*.62)%(W+S*.9)+0; h1,h2=(('d9604a','9a3040'),('e8b84a','a87a28'),('5a8ac8','2f4f92'),('7ab86a','3f7a48'))[k]; dyn(fr,x,gy+S*.045+S*.014*math.sin(t*3+k*2),S*.5,S*.4,lambda c:(c.rotate(.10*math.sin(t*2.4+k*2)),snowcar(c,S*.36,h1,h2,wheels=False)))
    wav(fr,t,gy+S*.03,H*1.05,SEA[1:],26,4,260,seed=5,sp=2.4); breaker(fr,cm,1,W*V(.42,.34),H*V(.90,.88),S*V(.62,.56),t*1.3,reach=.8+.2*math.sin(t*3)); b=beat(t); act(fr,cm,1,W*V(.64,.64),H*V(.775,.765)+S*.016*math.sin(t*3),S*V(.42,.44),lambda c:ironsurf(c,b,t),rim='ffe8b0',side=1,shade=('1a2a5a',.08),wide=3.2); spray(fr,t,W*V(.52,.46),H*V(.80,.80),S*.22,80,sz=9); wav(fr,t,H*V(.80,.80),H*1.05,SEA[1:],30,4,300,seed=2,i0=1,sp=2.6); snow(fr,t*1.2,170,wind=-260); return fr,e
# ---- 28 we'll tell the kids
def s_kids(t):
    fr=base(); e=M.level(t); q=prog(t,135.1,137.2); cm=Cam(1.0+.08*ez(q),fx=cx,fy=H*.5); fl=H*V(.76,.77)
    def bg(c): room(c,fl,'2c2a5c','5a4a80','7a5670','221840'); rrect(c,W*V(.34,.12),fl-S*.14,S*V(.66,.80),S*.12,20); col(c,'f4503f'); c.fill(); rrect(c,W*V(.33,.10),fl-S*.20,S*.05,S*.22,8); rrect(c,W*V(.34,.12)+S*V(.64,.78),fl-S*.26,S*.05,S*.28,8); col(c,'e0b070'); c.fill()
    cm.put(fr,Y('G0',lambda:lay(bg)),.9); glow(fr,W*V(.88,.9),H*V(.42,.5),int(S*.5),WARM,.5); w,h=int(S*V(.92,.86)),int(S*V(.50,.60)); X,Yy=cx-w/2,H*V(.10,.30); m=mini(w,h,t,.55,(.78,.24,.12),amp=.10); o=fr.copy(); inset(o,m,X,Yy); mk=Y('Gm',lambda:ragged(X,Yy+6,X+w,Yy+h-6,5,.03))[PY:PY+H,PX:PX+W]; fr=through(fr,o,mk); dyn(fr,X+w*.2,Yy+h*.36,S*.3,H*1.6,lambda c:(c.rotate(.06*math.sin(t*2)),cmoon(c,S*.075,2)))
    b=beat(t); s=math.sin(math.pi*b/2); KD=(dict(HIM,top='7fd86a',top2='4fa845'),dict(HER,top='ffd23f',top2='d9a020')); Hx=dict(HIM,hair='5a4c50'); Hw=dict(HER)
    act(fr,cm,1,cx,fl+S*.04,S*V(.62,.62),lambda c:(shade(c,60,.45,'1a0c20'),seat2(c,'he',-31,4+2*s,Hx,hnd=((-15,-3),(22,-58+4*s))),seat2(c,'she',31,-4+2*s,Hw,hnd=((-12,-5),(15,-3))),[(c.save(),c.translate(x,0),c.scale(.62,.62),seat2(c,w_,0,6*s*sg,P,hnd=((-14,-52+6*s*sg),(14,-52-6*s*sg))),c.restore()) for x,w_,P,sg in ((-9,'he',KD[0],1),(10,'she',KD[1],-1))]),rim='bff4ec',side=-1,shade=('1a1a48',.18),k=1,wide=2.6,tall=1.4); return fr,e
# ---- 29 and a window fan
def s_fan(t):
    fr=base(); e=M.level(t); q=prog(t,137.2,139.35); cm=Cam(1.04+.04*ez(q),fx=cx,fy=H*.5,dx=-10+20*q); OV(fr,cm,t,'I',H*V(.64,.62),(W*V(.56,.60),H*V(.24,.30),S*.09),amp=40,bot=H*1.0,e=e); boil(fr,t); fx_,fy_,R=W*V(.19,.22),H*V(.42,.40),S*V(.20,.20)
    X,Yy=cm.pt(fx_,fy_,1); a=t*17
    def fan(c):
        rrect(c,-R*1.28,-R*1.28,R*2.56,R*2.56,R*.16); col(c,'efe6ea'); c.fill(); c.arc(0,0,R*1.10,0,7); col(c,'26315f'); c.fill(); [(c.save(),c.rotate(a+k*1.2566),smooth(c,[(0,-R*.08),(R*.55,-R*.32),(R*.98,-R*.12),(R*.9,R*.14),(R*.3,R*.12)]),col(c,'8fd0e8',.72),c.fill(),c.restore()) for k in range(5)]; [(c.arc(0,0,R*k,0,7),c.set_line_width(4),col(c,'dfe5f0',.8),c.stroke()) for k in (.35,.72,1.10)]; [(c.move_to(0,0),c.line_to(math.cos(k*.785)*R*1.1,math.sin(k*.785)*R*1.1),c.stroke()) for k in range(8)]; c.arc(0,0,R*.20,0,7); col(c,'f4503f'); c.fill()
    dyn(fr,X,Yy,R*2.8,R*2.8,fan)
    for k in range(6): hh=('f4503f','ffd23f','ffffff','f48ac0','bff4e8','ffb52e')[k]; yy=Yy-R*.8+k*R*.32; o=[(X+R*.9+j*S*.035,yy+S*.022*(j/10)*math.sin(j*.8-t*16+k)) for j in range(V(13,10))]; cv2.polylines(fr,[P16(o)],False,bgr(hh),int(S*.007),cv2.LINE_AA,4)
    b=beat(t); s=math.sin(t*9); act(fr,cm,1,W*V(.66,.66),H*V(.82,.815),S*V(.56,.54),lambda c:(shade(c,46,.3,'0a3050'),fig(c,'he',12,-1,pal=HIM,hip=(1,-46),lean=-4,tilt=-5,hands=((-17,-60),(12,-84)),elb=(1,1),knee=(1,1)),fig(c,'she',-12,-1,pal=HER,lean=-7,tilt=6,hands=((-25,-66+3*math.sin(t*5)),(-21,-58-3*math.sin(t*5))),elb=(1,1),knee=(1,1),hair=(25,2+3*s),skirt=(9+1.5*s,5))),rim='fff6c8',side=1,shade=('0c3a6a',.04)); 
    wav(fr,t,H*V(.81,.805),H*1.05,SEA[1:],24,4,300,seed=2,i0=1); petals(fr,t,26,('47b866','2f9a58','ffd23f'),wind=620,fall=40,size=11); return fr,e
# ---- 30 every window in town turns blue
def s_town(t):
    fr=base(); e=M.level(t); q=prog(t,139.35,150.1); z=1.75-.72*ez(q*1.15); cm=Cam(z+.01*M.kick(t),fx=cx,fy=H*V(.53,.56)); gy=H*V(.87,.83); cm.put(fr,Y('J0',lambda:sky(WN)),.05); cm.put(fr,Y('J0s',lambda:stars(420,16,.6,milky=True)),.06); gr=ez(prog(t,142,149)); [glow(fr,W*(.1+.2*k),H*V(.50,.50),int(S*.55),'2fc6c4',.10*gr) for k in range(5)]
    BL=V(((.02,.20,.46),(.19,.17,.60),(.345,.31,.70),(.64,.17,.56),(.80,.21,.47)),((-.05,.30,.62),(.235,.53,.92),(.75,.32,.70))); wl=('3a3470','4a3568','5e406c','43386e','34407a')
    def W_(b):
        x,w,h=W*b[0],W*b[1]-S*.012,S*b[2]; n=max(2,int(w/(S*.115))); m=int(h/(S*.145)); ww=S*.058; return [(x+w*(i+.5)/n-ww/2,gy-h+S*.045+j*S*.145,ww,S*.082) for i in range(n) for j in range(m)],(x,gy-h,w,h)
    def twn(c):
        gables(c,gy,58,S*.16,S*.24,S*.20,S*.34,('1c2450','222a5a'),'10163a','aab8e0',('3a4478',),lit=.0)
        for k,b in enumerate(BL): ws,(x,y,w,h)=W_(b); bricks(c,x,y,x+w,gy+S*.02,wl[k%5],mix(wl[k%5],'0c1030',.35),k+3); rrect(c,x-S*.012,y-S*.022,w+S*.024,S*.034,S*.016); col(c,'f2f6ff'); c.fill(); [(c.rectangle(*wn),col(c,('ffcf86','2a3468','ffb86a','2a3468')[(i*7+k)%4]),c.fill(),rrect(c,wn[0]-4,wn[1]+wn[3]-3,wn[2]+8,S*.009,3),col(c,'eef4ff'),c.fill()) for i,wn in enumerate(ws)]
        snowbank(c,gy,S*.008,3,'dfe8ff','4a5c9c')
    cm.put(fr,Y('J1',lambda:lay(twn)),1); al=[]
    for k,b in enumerate(BL): al+=[(w,k) for w in W_(b)[0]]
    c0=min(range(len(al)),key=lambda i:abs(al[i][0][0]+al[i][0][2]/2-cx)+abs(al[i][0][1]-(H*V(.53,.56)-S*.04))); ox_,oy_=al[c0][0][0],al[c0][0][1]; zz=cm.z
    for i,(wn,k) in enumerate(al):
        d=math.hypot(wn[0]-ox_,wn[1]-oy_)/S; on=ez((t-(139.0 if i==c0 else 141.2+d*5.2))/.45)
        if on<=0: continue
        X,Yy=cm.pt(wn[0],wn[1],1)
        if X>W or X+wn[2]*zz<0 or Yy+wn[3]*zz<0: continue
        inset(fr,mini(wn[2]*zz,wn[3]*zz,t+i*.7,.50,(.7,.25,.14),amp=.12,n=3,seed=i%3),X,Yy,on); glow(fr,X+wn[2]*zz/2,Yy+wn[3]*zz/2,int(S*.085*zz),'35e0d8',(.34+.16*e)*on)
        p=max(0,1-abs(t-(141.4+d*5.2))*2.2); p>0 and i!=c0 and glow(fr,X+wn[2]*zz/2,Yy+wn[3]*zz/2,int(S*.10*zz),'d8fff8',.6*p)
    if zz>1.12: X,Yy=cm.pt(ox_+S*.029,oy_+S*.080,1); u=S*.00060*zz; b=beat(t); dyn(fr,X,Yy-S*.03*zz,S*.10*zz,S*.10*zz,lambda c:(c.translate(0,S*.03*zz),c.scale(u,u),dance(c,b,10,False,HIM,HER)),a=ez((zz-1.10)/.2))
    X,Yy=cm.pt(W*V(.80,.80),H*V(.235,.30),.2); glow(fr,W*V(.78,.78),H*V(.30,.32),int(S*.35),'ffe2a0',.30) if False else None; snow(fr,t,210,wind=26); flakes(fr,t,6); return fr,e
SC=[(6.35,s_hook),(10.35,s_roll),(14.5,s_out),(22.6,s_sofa),(26.35,s_scale),(30.35,s_jar),(34.75,s_bus),(37.5,s_kiss),(43.15,s_note),(47.7,s_paint),(51.75,s_towel),(56.15,s_waves),(60.55,s_eyes),(64.5,s_open),(67.6,s_reveal),(71.75,s_moon),(76.15,s_boots),(80.15,s_surf),(83.35,s_plane),(85.55,s_mat),(92.75,s_cut),(97.2,s_moore),(101.65,s_party),(109.45,s_under),(117.35,s_real),(125.35,s_wall),(128.6,s_burst),(130.95,s_moon2),(133.0,s_street),(135.1,s_ride),(137.2,s_kids),(139.35,s_fan),(999,s_town)]
L[0]=[['G',0,0]]; L[1][0][1]=2.75; L[1][0][2]=3.05; L[1][1][1]=3.05; L[1][1][2]=3.45
LY=Lyrics(L,skip=(0,),base='fffdf4',hot='ffd94a',y=H*V(.905,.40),size=V(76,98),maxw=V(.80,.86))
LY.L=[(a,min(b,125.25) if 120<a<125 else b,f,it) for a,b,f,it in LY.L]
_cur=[None]; TT='Ocean in the Living Room'; BRIGHT=(s_hook,s_roll,s_sofa,s_reveal,s_boots,s_surf,s_plane,s_mat,s_moore,s_party,s_fan,s_real,s_wall); CARD=(103.3,105.3); SCARD=(137.3,139.25)
def card(fr,t,a,b,x,y,rows,w,h,fs):
    """follow card = a cardboard sign on two strings, same cardboard as the moon; x,y = centre"""
    if not a<t<b: return
    k=min(1,(t-a)/.30); k=1-(1-k)**3*math.cos(k*4); o=ez((b-t)/.26); yy=y-(y+h)*(1-k)-(y+h)*(1-o); sw=.018*math.sin(t*3)+.03*(1-k)
    def bd(c):
        for s in (-1,1): c.move_to(s*w*.36,-h*.46); c.line_to(s*w*.34,-H); c.set_line_width(4); col(c,'f4ead8'); c.stroke()
        c.rotate(sw); c.rectangle(-w/2+9,-h/2+11,w,h); col(c,'04203c',.45); c.fill(); r=np.random.default_rng(6); p=[(-w/2+w*j/16,-h/2+r.uniform(-4,4)) for j in range(17)]+[(w/2+r.uniform(-4,4),-h/2+h*j/5) for j in range(1,5)]+[(w/2-w*j/16,h/2+r.uniform(-4,4)) for j in range(17)]+[(-w/2+r.uniform(-4,4),h/2-h*j/5) for j in range(1,5)]; poly(c,p,'e2b878'); [(c.move_to(-w/2+6,-h/2+h*j/9),c.line_to(w/2-6,-h/2+h*j/9+2),c.set_line_width(2),col(c,'b8884e',.35),c.stroke()) for j in range(1,9)]
        for s in (-1,1): c.save(); c.translate(s*w*.35,-h/2); c.rotate(s*.1); c.rectangle(-34,-13,68,26); col(c,'fff6dc',.8); c.fill(); c.restore()
    dyn(fr,x,yy,w*1.1,h+2*H,bd); n=len(rows)
    for j,(ic,tx,hh) in enumerate(rows):
        f=font('story',fs[j]); W_=f.getlength(tx)+(fs[j]*1.7 if ic else 0); xx=x-W_/2; Yr=yy+(j-(n-1)/2)*h*(.27 if n>2 else .42)
        if ic: dyn(fr,xx+fs[j]*.55,Yr,fs[j]*2.4,fs[j]*2,lambda c:(rrect(c,-fs[j]*.60,-fs[j]*.42,fs[j]*1.2,fs[j]*.84,fs[j]*.22),col(c,'d83a34'),c.fill(),poly(c,[(-fs[j]*.16,-fs[j]*.22),(-fs[j]*.16,fs[j]*.22),(fs[j]*.24,0)],'fffaf0')) if ic=='play' else (rrect(c,-fs[j]*.44,-fs[j]*.44,fs[j]*.88,fs[j]*.88,fs[j]*.25),c.set_line_width(fs[j]*.10),col(c,'2c3a66'),c.stroke(),c.arc(0,0,fs[j]*.20,0,7),c.stroke(),c.arc(fs[j]*.24,-fs[j]*.24,fs[j]*.06,0,7),c.fill())); xx+=fs[j]*1.55
        text(fr,tx,f,xx,Yr-fs[j]*.64,hh,anchor='l',shadow=0)
def frame(t):
    i=next(k for k,(b,_) in enumerate(SC) if t<b)
    if _cur[0]!=i: _L.clear(); _cur[0]=i
    fr,e=SC[i][1](t); b=SC[i][0]; X_=.16
    if i<len(SC)-1 and t>b-X_: n,_=SC[i+1][1](t); k=ez((t-b+X_)/X_); fr=cv2.addWeighted(fr,1-k,n,k,0)
    B_=SC[i][1] in BRIGHT; fr=grade(fr,e*(.06 if B_ else .20),bloom=-.16 if B_ else .06)
    if SNIP:
        a=ez((128.9-t)/.3); text(fr,"For couples too broke",font('story',80),cx-V(0,0),H*.160,'ffffff',a) if False else None
        for j,(s_,h_) in enumerate((("For anyone too broke",'ffffff'),("for a beach trip",'ffd94a'))): text(fr,s_,font('story',76),V(0,70),H*.088+j*86+74,h_,a,anchor='l')
        if 125.6<t<146.3: LY.draw(fr,t)
        card(fr,t,*SCARD,360,H*.205,[('play','Subscribe on YouTube','2c3a66'),('cam','@g9.vibe on Instagram','2c3a66')],600,170,(46,46)); cta(fr,t,146.5,TT,'on this channel')
    else:
        a=ez((5.9-t)/.4)
        if t<6.0: x=V(92,cx-70); y0=H*V(.095,.06); text(fr,'G9 Media presents',font('story',44),x,y0-54,'ffffff',a*ez((t+.25)/.3),anchor=V('l','m')); [text(fr,w,font('title',int(sz)),x,y0+dy,h,a,anchor=V('l','m'),shadow=.9) for w,sz,dy,h in (('Ocean in the',V(128,112),0,'fffdf4'),('Living Room',V(160,130),V(132,116),'ffd94a'))]
        LY.draw(fr,t); card(fr,t,*CARD,W*V(.215,.34),H*V(.185,.215),[(None,'New G9 songs every other day','a8322c'),('play','subscribe on YouTube','2c3a66'),('cam','@g9.vibe on Instagram','2c3a66')],V(700,640),V(228,215),V((44,42,42),(40,39,39))); k=ez((t-146.3)/.8)
        if k>0: f=font('title',V(128,78)); y0=H*V(.085,.19); g=np.clip(1-np.arange(H)/(H*V(.60,.42)),0,1)**.6; fr=(fr*(1-.45*k*g)[:,None,None]).astype(np.uint8); text(fr,TT,f,V(cx-40,cx-0),y0,'ffd94a',k); text(fr,'Created and produced by G9 Media',font('story',V(56,54)),V(cx-40,cx),y0+V(168,140),'fffdf4',ez((t-146.8)/.5)); text(fr,'Subscribe for new songs',font('story',V(46,42)),V(cx-40,cx),y0+V(246,216),'bff4ec',ez((t-147.2)/.5))
    logo(fr); f=ez((S1-t)/.5); return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__': main(frame,S0,S1)
