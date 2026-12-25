from city import *
from lines import load
SNIP=VERT and os.environ.get('SNIP','1')=='1'
S0,S1=(3061/30,123.6) if SNIP else (0,136.6)
L=load(); M=Music(); cx=W/2
V=lambda a,b:b if VERT else a
BT=[b['time_s'] for b in json.load(open('beats.json'))['beats']]
def beat(t): return float(np.interp(t,BT,range(len(BT)))) if t<BT[-1] else len(BT)-1+(t-BT[-1])/.838
_L={}
def Y(k,fn):
    if k not in _L: _L[k]=fn()
    return _L[k]
def base(): return np.zeros((H,W,3),np.uint8)
def addpoly(fr,pts,h,a,blur=5):
    o=np.zeros((H//4,W//4,3),np.uint8); cv2.fillPoly(o,[np.int32([(p[0]*4,p[1]*4) for p in pts])],bgr(h),cv2.LINE_AA,4); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),blur),(W,H),interpolation=cv2.INTER_LINEAR),alpha=a),fr)
NT=[(0,'050a24'),(.3,'0f1d52'),(.55,'2b3a86'),(.72,'6a559e'),(.86,'b7739f'),(1,'d98a94')]
DW=[(0,'2a3f8f'),(.25,'6a6fc0'),(.45,'d08ab0'),(.6,'ff9f8f'),(.74,'ffd08a'),(1,'fff0c0')]
WN=('ffd98f','ffc66a','9fc6ff'); BL='8fb8ff'
CT=('1a2560','35448e','7280c6','c3cdf6'); CD=('8a5a9e','d8809c','ffb596','fff0cc')
def bokeh(fr,t,seed=3,n=46,y0=.12,y1=.8,hs=('ffb35a','ffd68a','6f9bff','ff7f8f','8fd0ff'),a=.55,s=1):
    r=np.random.default_rng(seed); o=np.zeros((H//4,W//4,3),np.uint8)
    for k in range(n):
        x,y,p=r.random(3); rr=int(S*(.012+.030*r.random())*s/4)+2; b=.5+.5*math.sin(t*.7+p*9); cv2.circle(o,(int((x*W+6*math.sin(t*.3+p*6))/4),int(H*(y0+(y1-y0)*y)/4)),rr,tuple(int(v*(.35+.4*b)) for v in bgr(hs[k%len(hs)])),-1,cv2.LINE_AA)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),1.2),(W,H),interpolation=cv2.INTER_LINEAR),alpha=a),fr)
def floor_shadow(c,w,a=.55,h='02030c'): c.save(); c.scale(1,.13); rad(c,0,0,w,h,a); c.restore()
# ---- 1 / 14 the sky is typing
def skycloud(tn): 
    x,y=W*V(.64,.52),H*V(.50,.345); w,h=W*V(.60,.98),H*V(.40,.21)
    return over(cloud(x-w*.20,y-h*.06,w*.62,h*.80,15,tones=tn),cloud(x+w*.20,y-h*.06,w*.62,h*.78,17,tones=tn),cloud(x,y,w*.92,h*.92,5,tones=tn),cloud(x-w*.30,y+h*.24,w*.20,h*.22,8,tones=tn),cloud(x-w*.42,y+h*.42,w*.10,h*.12,9,tones=tn))
def s_sky(t): return sky_(t,False)
def s_dawn(t): return sky_(t,True)
def sky_(t,dn):
    fr=base(); e=M.level(t); q=(t-107.6)/7 if dn else t/10.3; p='d' if dn else 'n'; cm=Cam(1.12-.09*ez(q) if dn else 1.0+.10*ez(q),dx=V(24,14)*(q-.5),dy=5*math.sin(t*.5),fx=W*.55,fy=H*.55)
    cm.put(fr,Y(p+'0',lambda:sky(DW if dn else NT)),.05); cm.put(fr,Y(p+'1',lambda:cv2.convertScaleAbs(stars(420,8,.55),alpha=.25 if dn else .9)),.05)
    if dn: x,y=cm.pt(W*V(.30,.5),H*.735,.15); glow(fr,x,y,S*.75,'ffd890',.55+.2*e); cv2.circle(fr,(int(x),int(y)),int(S*.085),bgr('fffbe6'),-1,cv2.LINE_AA)
    cm.put(fr,Y(p+'2',lambda:over(cloud(W*.10,H*.70,W*.7,H*.12,21,tones=CD if dn else CT),cloud(W*.98,H*.71,W*.6,H*.12,23,tones=CD if dn else CT))),.12,ox=t*2%200-100)
    ox=6*math.sin(t*.35); cm.put(fr,Y(p+'3',lambda:skycloud(('6f4590','a85a8c','e0808a','ffbf98') if dn else CT)),.22,ox=ox)
    x,y=cm.pt(W*V(.64,.52),H*V(.365,.275),.22); a=1 if dn else ph_vis(t,[(-1,5.95),(7.0,11)]); dots(fr,x+ox,y,S*V(.047,.056),S*V(.155,.20),t,a,h='fffdf0' if dn else 'fff4d6',gh='ffd070' if dn else 'ffe2a0',mode='hold' if dn else 'type',halo=2.0 if dn else 4.2,e=0 if dn else e)
    W1=('ffe7b0','ffd28a') if dn else WN; cc=(('b67a9c','d9969c'),('8a5a8e','a86c90'),('5a3f78','744a80')) if dn else (('24327a','34408c'),('18235a','212d6c'),('0e1540','151d50'))
    cm.put(fr,Y(p+'4',lambda:lay(lambda c:city(c,H*V(.80,.74),3,*cc[0],W1,hmin=H*.05,hmax=H*V(.20,.13),lit=.30))),.35)
    cm.put(fr,Y(p+'5',lambda:lay(lambda c:city(c,H*V(.90,.82),14,*cc[1],W1,hmin=H*.06,hmax=H*V(.22,.15),lit=.38))),.55)
    cm.put(fr,Y(p+'6',lambda:lay(lambda c:city(c,H*V(1.02,.92),29,*cc[2],W1,hmin=H*.05,hmax=H*V(.17,.13),lit=.34))),.8)
    if dn:
        for k in range(7): X=(W*(.1+.07*k)+(t-107)*34*(1+k%3*.3))%W; Yy=H*(V(.60,.50)+.022*(k%3))+8*math.sin(t+k); f=math.sin(t*7+k)*S*.009; w=S*.016; cv2.polylines(fr,[np.int32([(X-w,Yy-f),(X-w*.4,Yy-abs(f)*.2-3),(X,Yy),(X+w*.4,Yy-abs(f)*.2-3),(X+w,Yy-f)])],False,bgr('6a3f70'),3,cv2.LINE_AA)
    px=W*V(.155,.5) if not dn else W*V(.80,.5); fy=H*V(1.0,.965); hh=S*V(.52,.56)
    def fg(c):
        rl='2a1c3e' if dn else '070a1e'; c.rectangle(-PX,fy,LW,H); col(c,rl); c.fill()
        c.rectangle(-PX,fy-hh*.55,LW,9); col(c,'5a3a5e' if dn else '26326a'); c.fill()
        for k in range(60): c.rectangle(-PX+k*S*.045,fy-hh*.55,4,hh*.55); col(c,rl,.85); c.fill()
        person(c,px,fy+4,hh,coat='3a4676' if dn else '2c3866',pants='161a30',hair='120e22',rim='ffe0a0' if dn else 'ffc98a',side=-1 if dn else 1,arm=.55)
    cm.put(fr,Y(p+'7',lambda:lay(fg)),1.15); s=-1 if dn else 1; x,y=cm.pt(px+s*hh*.232,fy-hh*.665,1.15)
    dyn(fr,x,y,hh*.16,hh*.2,lambda c:(c.rotate(.12*s),rrect(c,-hh*.026,-hh*.05,hh*.052,hh*.10,6),col(c,'0a0d22'),c.fill(),rrect(c,-hh*.021,-hh*.044,hh*.042,hh*.088,4),col(c,'cfe0ff'),c.fill())); glow(fr,x,y,hh*.30,BL,.55)
    motes(fr,t,16,'ffe9b0' if dn else 'cfe0ff',size=3,a=.6,y0=.1,y1=.8); return fr,e
# ---- 2 the phone on the sill
def s_sill(t):
    fr=base(); e=M.level(t); q=(t-10.3)/8.2; cm=Cam(1.03+.12*ez(q),dx=-14+28*q,fx=W*V(.62,.5),fy=H*.5)
    cm.put(fr,Y('s0',lambda:sky([(0,'0a1236'),(.5,'1f2d70'),(.8,'4a3f86'),(1,'4a3f86')])),.05); bokeh(fr,t,s=V(1.6,1.8),y0=.25); rain(fr,t,60,a=.18)
    r=np.random.default_rng(4)
    for k in range(70):   # drops on the glass
        x,y,p,z=r.random(4); sl=k%5==0; yy=((y+(t*.05*(1+z) if sl else 0))%1)*H*.86; X=int(x*W+(4*math.sin(yy*.03+k) if sl else 0)); rr=int(S*(.003+.006*p)); Yy=int(yy)
        if sl: cv2.line(fr,(X,Yy-int(S*.06)),(X,Yy),bgr('5a72b8'),2,cv2.LINE_AA)
        cv2.circle(fr,(X,Yy),rr,bgr('7f9ae0'),-1,cv2.LINE_AA); cv2.circle(fr,(X-rr//3,Yy-rr//3),max(1,rr//3),(255,245,235),-1,cv2.LINE_AA)
    sy=H*V(.90,.86)
    def fg(c):
        for a in ((-PX,-PY,PX+W*V(.045,.04),LH),(W*V(.955,.96),-PY,LW,LH),(W*V(.30,-.5),-PY,18,LH)): c.rectangle(*a); col(c,'0c1030'); c.fill()
        c.rectangle(-PX,sy,LW,H); lin(c,0,sy,0,H+PY,[(0,'3a3566',1),(1,'12102e',1)]); c.fill(); c.rectangle(-PX,sy,LW,5); col(c,'8f9be0',.7); c.fill()
        X,u=W*V(.17,.20),S*V(.17,.15); smooth(c,[(X-u*.5,sy+8),(X-u*.52,sy-u*.8),(X-u*.5,sy-u*.95),(X+u*.5,sy-u*.95),(X+u*.52,sy-u*.8),(X+u*.5,sy+8)]); lin(c,X-u*.5,0,X+u*.5,0,[(0,'8a3f3c',1),(1,'d9705a',1)]); c.fill(); c.arc(X+u*.58,sy-u*.45,u*.22,0,7); c.set_line_width(u*.10); col(c,'c25f4e'); c.stroke(); c.save(); c.translate(X,sy-u*.95); c.scale(1,.18); c.arc(0,0,u*.48,0,7); c.restore(); col(c,'3a1820'); c.fill()
    cm.put(fr,Y('s1',lambda:lay(fg)),1); x,y=cm.pt(W*V(.17,.20),sy-S*.18); steam(fr,t,x,y,S*.34,a=.22,colr='cfd8ff')
    pw,phh=S*V(.40,.52),S*V(.80,.98); X,Yc=W*V(.64,.60),sy-phh/2+10; vis=ph_vis(t,[(9,13.0),(15.0,16.0)])
    def ui(c,w,h):
        for k,(s,yy,ww,hh,n) in enumerate(((-1,-.36,.58,.085,2),(1,-.24,.44,.055,1),(-1,-.13,.50,.085,2),(1,.0,.62,.115,3),(1,.12,.30,.055,1))):
            bx=s*(w/2-w*ww/2-w*.06); bubble(c,bx,h*yy,w*ww,h*hh,'33407c' if s<0 else '4a78f0',tail=s)
            for j in range(n): rrect(c,bx-w*ww*.38,h*yy+(j-(n-1)/2)*h*.030-h*.006,w*ww*(.76 if j<n-1 or n==1 else .45),h*.012,9); col(c,'aebaf0' if s<0 else 'e2ebff',.75); c.fill()
        rrect(c,-w*.44,h*.40,w*.88,h*.065,40); c.set_line_width(3); col(c,'5a6cb8'); c.stroke()
        if vis>.01: bubble(c,-w*.24,h*.255,w*.40,h*.10,'33407c',a=vis,tail=-1)
    x,y=cm.pt(X,Yc,1.12); z=1+(cm.z-1)*1.12; glow(fr,x,y,phh*.85*z,'6f95ff',.40+.15*e); dyn(fr,x,y,pw*1.15,phh*1.1,lambda c:phone(c,pw,phh,ui),z=z)
    w_=pw*.91*z; h_=phh*.955*z; dots(fr,x-w_*.24,y+h_*.262,pw*.032*z,pw*.095*z,t,vis,halo=3)
    addpoly(fr,[(x-pw*.45,cm.pt(0,sy)[1]+4),(x+pw*.45,cm.pt(0,sy)[1]+4),(x+pw*.7,H),(x-pw*.7,H)],BL,.30,10); return fr,e
# ---- 3 night train over the river
def s_train(t):
    fr=base(); e=M.level(t); q=(t-18.5)/9.6; cm=Cam(1.10-.08*ez(q),dx=-40+80*q,fy=H*.6); ry=H*V(.70,.66); vy=H*V(.585,.565)
    cm.put(fr,Y('r0',lambda:sky(NT)),.05); cm.put(fr,Y('r1',lambda:stars(420,15,.5)),.05); cm.put(fr,Y('r2',lambda:over(cloud(W*.2,H*.60,W*.8,H*.18,51,tones=CT),cloud(W*.92,H*.58,W*.6,H*.22,53,tones=CT))),.12,ox=q*30)
    cm.put(fr,Y('r3',lambda:lay(lambda c:city(c,ry+4,31,'1b2766','2a3478',WN,hmin=H*.05,hmax=H*V(.26,.17),lit=.38))),.3)
    tx=W*V(.72,.74); 
    def tw(c):
        for k in range(3): X=tx+(k-1)*S*.10; c.move_to(X-9,ry); c.line_to(X-3,H*V(.27,.27)); c.line_to(X+3,H*V(.27,.27)); c.line_to(X+9,ry); col(c,'18225c'); c.fill()
    cm.put(fr,Y('r4',lambda:lay(tw)),.3); x,y=cm.pt(tx,H*V(.27,.27),.3); dots(fr,x,y,S*.013,S*.10,t,1,h='ffd9d0',gh='ff7f7a',halo=5)
    cm.put(fr,Y('r5',lambda:lay(lambda c:dashsea(c,ry,'2a3a86','070c2a',5,'9fb4ff',220))),.6); 
    for k,(X,h) in enumerate(((.15,'ffc66a'),(.33,'ffd98f'),(.5,'9fc6ff'),(.64,'ffc66a'),(.86,'ffb060'))): x,_=cm.pt(W*X,0,.5); glitter(fr,t,x,ry+6,H*V(.96,.98),S*.05,S*.10,h,34,.5,seed=k)
    n=8; cw,ch=S*.62,S*.135; TL=cw*3+30
    def car(c):
        for j in range(3):
            X=j*(cw+12)+6; rrect(c,X,8,cw,ch,24); lin(c,0,8,0,8+ch,[(0,'8fa0d8',1),(.25,'4a5a9e',1),(1,'2a356e',1)]); c.fill(); c.rectangle(X+4,8+ch*.74,cw-8,6); col(c,'ff8a6a'); c.fill()
            for k in range(n):
                a=X+22+k*(cw-44)/n; blue=j==1 and k==4; rrect(c,a+5,8+ch*.22,(cw-44)/n-10,ch*.42,7); col(c,'a9c8ff' if blue else 'ffdc96'); c.fill()
                if (k*7+j*3)%4==1 or blue:
                    m=a+(cw-44)/n/2; c.save(); rrect(c,a+5,8+ch*.22,(cw-44)/n-10,ch*.42,7); c.clip(); col(c,'1a2150'); c.arc(m,8+ch*.44,9,0,7); c.fill(); smooth(c,[(m-15,8+ch*.7),(m-13,8+ch*.54),(m,8+ch*.50),(m+13,8+ch*.54),(m+15,8+ch*.7)]); c.fill(); c.restore()
    P=Y('car',lambda:patch(TL,ch+24,car)); X=W*1.02-(q*1.06)*(W+TL*.62); x,y=cm.pt(X,vy-ch-14,.8); d=ry-vy
    refl=P[::-1]; paste(fr,refl,x,ry+(ry-vy)*.9+20,.30); glow(fr,x+cw*1.6,y+ch*.5,S*.30,BL,.35); paste(fr,P,x,y); 
    def via(c):
        c.rectangle(-PX,vy,LW,S*.030); lin(c,0,vy,0,vy+S*.03,[(0,'4a5596',1),(1,'222b62',1)]); c.fill(); aw=S*.42
        for k in range(-1,int(W/aw)+3):
            X=k*aw-PX*.5; c.move_to(X,vy+S*.028); c.line_to(X+aw,vy+S*.028); c.line_to(X+aw,ry+S*.05); c.line_to(X+aw-18,ry+S*.05); c.curve_to(X+aw-18,vy+S*.05,X+18,vy+S*.05,X+18,ry+S*.05); c.line_to(X,ry+S*.05); c.close_path(); lin(c,0,vy,0,ry,[(0,'2c3672',1),(1,'131a44',1)]); c.fill()
    cm.put(fr,Y('r6',lambda:lay(via)),.8); rain(fr,t,90,a=.20); motes(fr,t,14,'ffe0a0',size=3,a=.5); return fr,e
# ---- 4 the bigger table
def panes(c,x0,x1,y0,y1,n,h='0b0f2c',w=16):
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-PX,-PY,LW,LH); c.rectangle(x0,y0,x1-x0,y1-y0); col(c,h); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
    for k in range(1,n): c.rectangle(x0+(x1-x0)*k/n-w/2,y0,w,y1-y0); c.fill()
def dchair(c,x,y,h,f,hh,h2):
    """dining chair, side view; f = way it faces, y = floor"""
    u=h/100; col(c,hh)
    for a in (-13,12): c.move_to(x+a*u,y-44*u); c.line_to(x+a*1.12*u,y); c.set_line_width(4*u); c.stroke()
    poly(c,[(x-16*u,y-48*u),(x+16*u,y-48*u),(x+16*u,y-42*u),(x-16*u,y-42*u)],hh); c.move_to(x-f*13*u,y-46*u); c.curve_to(x-f*16*u,y-66*u,x-f*17*u,y-84*u,x-f*20*u,y-100*u); c.set_line_width(7*u); col(c,h2); c.stroke()
def pend(c,xs,y,h='1a2050'):
    for X in xs: c.move_to(X,-PY); c.line_to(X,y); c.set_line_width(3); col(c,h); c.stroke(); c.move_to(X-S*.040,y+S*.018); c.curve_to(X-S*.036,y-S*.022,X+S*.036,y-S*.022,X+S*.040,y+S*.018); c.close_path(); col(c,h); c.fill()
def s_table(t):
    fr=base(); e=M.level(t); q=(t-28.1)/10.1; cm=Cam(1.14-.12*ez(q),dx=V(-70,-60)+V(100,110)*ez(q),fx=W*.3,fy=H*.66)
    cm.put(fr,Y('b0',lambda:sky(NT)),.05); cm.put(fr,Y('b1',lambda:stars(260,5,.5,milky=False)),.05); wy=H*V(.70,.66)
    cm.put(fr,Y('b2',lambda:lay(lambda c:(city(c,wy+60,41,'22307a','303c88',WN,hmin=H*.10,hmax=H*.34,lit=.32),city(c,wy+60,44,'121a4c','1a2460',WN,hmin=H*.05,hmax=H*.22,lit=.4)))),.3)
    fl=H*V(.80,.80); ty=fl-S*V(.225,.20); hh=S*V(.60,.54); dx=W*V(.90,.93)
    def rm(c):
        panes(c,W*V(.04,.03),W*V(.80,.80),H*V(.07,.12),wy,V(5,3)); c.rectangle(-PX,fl-6,LW,H); lin(c,0,fl,0,H+PY,[(0,'2c3168',1),(1,'0a0d28',1)]); c.fill()
        for k in range(9): c.save(); c.translate(W*(.08+.09*k),fl+10); c.scale(1,.25); rad(c,0,0,S*.12,'7f95e8',.18); c.restore()
        dw,dh=S*V(.20,.20),S*V(.52,.46); c.rectangle(dx-dw/2-14,fl-dh-14,dw+28,dh+14); col(c,'3a417c'); c.fill(); c.rectangle(dx-dw/2,fl-dh,dw,dh); lin(c,0,fl-dh,0,fl,[(0,'20275c',1),(1,'161b46',1)]); c.fill(); [ (c.rectangle(dx-dw*.36,fl-dh+a*dh,dw*.72,dh*.36),c.set_line_width(4),col(c,'4a5496'),c.stroke()) for a in (.08,.54)]; c.arc(dx-dw*.36,fl-dh*.47,8,0,7); col(c,'ffd28a'); c.fill()
        c.rectangle(dx-dw/2,fl-5,dw,5); col(c,'ffd9a0'); c.fill()
    cm.put(fr,Y('b3',lambda:lay(rm)),1); xs=[W*V(.24+.16*k,.22+.24*k) for k in range(3)]; py=H*V(.235,.255)
    x0,x1=W*V(.13,.10),W*V(.76,.80); sx=W*V(.10,.10)
    def tb(c):
        pend(c,xs,py)
        for k in range(V(4,2)):
            X=x0+S*V(.36,.34)+k*S*V(.215,.24); w=S*.055; top=ty-S*.125
            for a in (-1,1): c.move_to(X+a*w,fl-S*.01); c.line_to(X+a*w*.92,top+8); c.set_line_width(S*.011); col(c,'2c3778'); c.stroke()
            for j in range(3): rrect(c,X-w*.95,top+j*S*.034,w*1.9,S*.017,8); col(c,('4a58a4','3c4a92','323f82')[j]); c.fill()
            c.rectangle(X-w*1.1,ty+S*.055,w*2.2,S*.018); col(c,'323f82'); c.fill()
        dchair(c,sx,fl+S*.03,hh*.66,1,'1c2456','28326e')
    cm.put(fr,Y('b4',lambda:lay(tb)),1)
    act(fr,cm,1,sx,fl+S*.03,hh,lambda c:(coat(c,'he',0,1,seat=True,lean=7+math.sin(t*.8),tilt=8,front=(21,-46),back=(18,-44),pal=dict(top='3d4d80'))),rim='ffcf8a',side=1)
    def tp(c):
        c.rectangle(x0,ty,x1-x0,S*.022); lin(c,0,ty,0,ty+S*.022,[(0,'b98a6a',1),(1,'5a3f4e',1)]); c.fill()
        for X in (x0+S*.16,x1-S*.05): c.rectangle(X,ty+S*.022,S*.018,fl+S*.03-ty-S*.022); col(c,'3a2a44'); c.fill()
        X=x0+S*.10; c.save(); c.translate(X,ty-3); c.scale(1,.22); c.arc(0,0,S*.05,0,7); c.restore(); col(c,'e8ecff'); c.fill(); rrect(c,X+S*.09,ty-S*.055,S*.030,S*.055,5); col(c,'9fb8ff',.55); c.fill()
        rrect(c,X+S*.15,ty-S*.010,S*.09,S*.011,4); col(c,'0a0d22'); c.fill(); rrect(c,X+S*.155,ty-S*.013,S*.08,S*.004,2); col(c,'cfe0ff'); c.fill()
    cm.put(fr,Y('b5',lambda:lay(tp)),1)
    for k,X in enumerate(xs): x,y=cm.pt(X,py+S*.02); glow(fr,x,y,S*.20,'ffb35a',.50+.2*e); glow(fr,x,y+4,S*.045,'fff0c0',.95); addpoly(fr,[(x-S*.04,y),(x+S*.04,y),(x+S*.16,cm.pt(0,ty)[1]),(x-S*.16,cm.pt(0,ty)[1])],'ffc070',.10,8)
    X=x0+S*.295; x,y=cm.pt(X,ty-10); on=ez((t-34.6)/.4); glow(fr,x,y,S*.16,BL,.35+.25*on*(.5+.5*math.sin(t*9)))   # everybody calls
    for k in range(9):
        v=(t-34.7-k*.36)/2.0
        if 0<v<1: w=S*(.050+.012*(k%3)); xx=x+S*(.10*math.sin(k*2.1)+.10*v*math.sin(k*1.3+t)); yy=y-S*.03-v*S*.30; dyn(fr,xx,yy,w*2,w*2,lambda c:(bubble(c,0,0,w*1.3,w*.72,('5f8cff','ff8a7a','ffd28a')[k%3],tail=(-1,1)[k%2]),[(c.arc((j-1)*w*.28,0,w*.07,0,7),col(c,'ffffff'),c.fill()) for j in (0,1,2)]),a=math.sin(math.pi*v)**.6)
    return fr,e
# ---- 5 numbers and nights
def s_bars(t):
    fr=base(); e=M.level(t); q=(t-38.2)/10; cm=Cam(1.0+.09*ez(q),dx=-20+40*q,fy=H*.6); cm.put(fr,Y('c0',lambda:sky([(0,'060a28'),(.4,'152460'),(.7,'3b3f92'),(.9,'8a5fa6'),(1,'a86f9e')])),.05); cm.put(fr,Y('c1',lambda:stars(500,33,.7)),.05)
    cm.put(fr,Y('c2',lambda:over(cloud(W*.15,H*.86,W*.8,H*.26,61,tones=CT),cloud(W*.9,H*.88,W*.8,H*.24,64,tones=CT))),.2,ox=q*26)
    n=V(11,7); R=S*V(.034,.040); nn=V(9,7)
    for k in range(nn):   # nights being counted
        on=ez((t-(41.7+k*.36*9/nn))/.5); X=W*V(.10+.092*k,.12+.127*k); yy=H*(V(.235,.27)-V(.11,.06)*math.sin(math.pi*(k+.5)/nn)); x,y=cm.pt(X,yy,.2); glow(fr,x,y,R*4,'ffe9b0',.45*on*math.sin(math.pi*(k+1)/(nn+1))); dyn(fr,x,y,R*2.4,R*2.4,lambda c:moonphase(c,0,0,R,(k+1)/(nn+1)),a=.25+.75*on)
    hs=[.16,.24,.20,.33,.29,.42,.37,.50,.46,.60,.66][-n:] if not VERT else [.16,.24,.21,.33,.30,.42,.50]; bw=W/(n+.6); g=bw*.80; top=[]
    def mk(i,lit):
        def f(c):
            hh=H*.72; c.rectangle(0,0,g,hh); lin(c,0,0,g,0,[(0,'1a2566' if lit else '10163e',1),(1,'2b3a8a' if lit else '161d4c',1)]); c.fill(); c.rectangle(0,0,g,7); col(c,'9fb8ff' if lit else '2a356e'); c.fill()
            if lit: windows(c,g*.06,16,g*.88,hh-16,V(5,5),24,('ffd98f','ffc66a','bcd4ff'),i+7,.62)
            else: windows(c,g*.06,16,g*.88,hh-16,5,24,('1d2656',),i+7,.62)
        return patch(g,H*.72,f)
    y0=H*V(.93,.93); z=cm.z
    for i in range(n):
        k=ez((t-38.2-i*.22)/2.2); hh=H*hs[i]*V(.75,.80)*(.12+.88*k)*(1+.02*M.kick(t)); x,y=cm.pt(bw*.3+i*bw+(bw-g)/2,y0-hh,1); off=ez((t-45.6-i*V(.17,.26))/.25); paste(fr,Y(f'bl{i}',lambda:mk(i,1)),x,y); 
        if off>0: paste(fr,Y(f'bd{i}',lambda:mk(i,0)),x,y,off)
        top.append((x+g/2,y))
    m=ez((t-39)/3.5); pts=np.float32(top); pts[:,1]-=S*.035; k=max(2,int(1+m*(len(pts)-1)+.99)); o=np.zeros((H//2,W//2,3),np.uint8); cv2.polylines(o,[np.int32(pts[:k]/2)],False,bgr('6fe0d0'),3,cv2.LINE_AA); a=.9*(1-.75*ez((t-45.6)/2)); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),5),(W,H)),alpha=a),fr); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(o,(W,H)),alpha=a),fr)
    x,y=top[-1]; hh=S*V(.20,.20); dyn(fr,x,y+3-hh*.5,hh*.9,hh*1.2,lambda c:person(c,0,hh*.5,hh,coat='3a4a82',pants='141830',hair='120e22',rim='ffe0a8',side=-1)); glow(fr,x,y-hh*.6,hh*.9,BL,.35)
    cm.put(fr,Y('c9',lambda:lay(lambda c:city(c,H*1.02,71,'080c28','0b1032',('ffc66a',),hmin=H*.03,hmax=H*.10,lit=.12))),1.3); motes(fr,t,18,'ffe6b0',size=3,a=.6,y0=.2); return fr,e
# ---- 6 a lot of people clapping
def s_stage(t):
    fr=base(); e=M.level(t); q=(t-48.3)/6.1; cm=Cam(1.02+.14*ez(q),fx=W*V(.62,.58),fy=H*.56); hy=H*V(.40,.42)
    cm.put(fr,Y('g0',lambda:sky([(0,'14082a'),(.35,'4a1f56'),(.52,'b8566a'),(.62,'6a2a58'),(1,'1a0a2c')])),.05); bokeh(fr,t,9,40,.10,.36,('ffd98f','ffb35a','ff8f8f'),.6)
    for k in range(5): x=W*(.10+.20*k); a=.10*math.sin(t*.9+k); addpoly(fr,[(x-14,-20),(x+14,-20),(x+W*(.10+a),H*.8),(x+W*(-.10+a),H*.8)],('ffd08a','ff9aa0')[k%2],.16+.08*e,9)
    b=beat(t)*2; sx,sr=W*V(.62,.58),4
    for r in range(6):   # rows of the hall, far to near
        d=r/5; yy=hy+H*V(.36,.36)*d**1.25; s=S*(.030+.055*d); n=int(W/(s*2.3))+3; z=.5+.12*r; sh=mix('c25f6e','160a26',.35+.65*d)
        def rowp(ph):
            def f(c):
                c.translate(0,s*2.6); rr=np.random.default_rng(r*9)
                for i in range(n):
                    X=(i+.5*(r%2))*s*2.3-s; j=rr.uniform(-.12,.12)*s
                    if r==sr and abs(X-(sx+60))<s*1.2: continue
                    col(c,sh); c.arc(X,j-s*.9,s*.52,0,7); c.fill(); smooth(c,[(X-s*1.0,s*1.6),(X-s*.86,j),(X-s*.3,j-s*.34),(X+s*.3,j-s*.34),(X+s*.86,j),(X+s*1.0,s*1.6)]); c.fill()
                    g=s*(.10+.26*(ph if i%2 else 1-ph)); 
                    if rr.random()<.72:
                        for m in (-1,1): c.move_to(X+m*s*.75,j+s*.3); c.line_to(X+m*(g+s*.10),j-s*1.35); c.set_line_width(s*.27); c.stroke()
                    c.arc(X,j-s*.9,s*.52,3.9,5.6); c.set_line_width(s*.06); col(c,'ffc98a',.55); c.stroke()
            return patch(W+120,s*5,f)
        p=Y(f'g{r}{int(b)%2}',lambda:rowp(int(b)%2)); y=(yy-H*.56)*(1+(cm.z-1)*z)+H*.56; paste(fr,p,-60,y-s*2.6)
        if r==sr:   # the one empty seat
            x=sx; glow(fr,x,y-s*.2,s*4.2,'7fa8ff',.62+.1*math.sin(t*2)); addpoly(fr,[(x-10,0),(x+10,0),(x+s*1.5,y+s),(x-s*1.5,y+s)],'9fc0ff',.28,6)
            dyn(fr,x,y+s*.2,s*4,s*4,lambda c:(rrect(c,-s*.85,-s*1.25,s*1.7,s*1.7,s*.3),lin(c,0,-s*1.2,0,s*.5,[(0,'8fb2ff',1),(1,'33479a',1)]),c.fill(),rrect(c,-s*.68,-s*1.08,s*1.36,s*1.2,s*.22),col(c,'5674d0'),c.fill(),rrect(c,-s*.95,s*.35,s*1.9,s*.5,s*.18),col(c,'2a3a80'),c.fill()))
    petals(fr,t,46,('ffd36a','ff8f8f','8fb8ff','fff0c8'),seed=11,wind=18,fall=120,size=8)
    def fg(c): c.rectangle(-PX,H*V(.93,.92),LW,H); col(c,'0c0618'); c.fill(); person(c,W*V(.235,.26),H*V(.985,.95),S*V(.74,.70),coat='2c3866',pants='0f1226',hair='120e22',rim='ffcf9a',side=1)
    cm.put(fr,Y('g9',lambda:lay(fg)),1.2); return fr,e
# ---- 7 three lamps in the rain
def s_street(t):
    fr=base(); e=M.level(t); q=(t-54.4)/6.6; cm=Cam(1.0+.13*ez(q),fy=H*V(.62,.60)); vx,vy=cx,H*V(.60,.585)
    cm.put(fr,Y('w0',lambda:sky([(0,'070b26'),(.35,'17255e'),(.6,'5a4f98'),(1,'5a4f98')])),.05)
    def bl(c):
        city(c,vy+8,81,'26317a','343d86',WN,hmin=H*.05,hmax=H*.18,lit=.35); r=np.random.default_rng(6)
        for s in (-1,1):
            for k in range(5,-1,-1):
                a=V(.075,.10)*1.62**k; b=V(.075,.10)*1.62**(k+1); X0,X1=vx+s*W*a,vx+s*W*b; ht=H*V(.30,.26)*r.uniform(.8,1.25); f=lambda X:abs(X-vx)/(W*V(.36,.50)); t0,t1=vy-ht*f(X0)*1.6,vy-ht*f(X1)*1.6; g0,g1=vy+H*V(.34,.30)*f(X0),vy+H*V(.34,.30)*f(X1); hh=mix('2a3580','0b1030',min(1,k/4)); poly(c,[(X0,t0),(X1,t1),(X1,g1),(X0,g0)],hh)
                for i in range(4):
                    for j in range(9):
                        if r.random()<.45:
                            u0,u1=(i+.25)/4,(i+.75)/4; Q=lambda u,v:(X0+(X1-X0)*u,(t0+(t1-t0)*u)*(1-v)+(g0+(g1-g0)*u)*v); v0,v1=.05+j*.09,.05+j*.09+.055; poly(c,[Q(u0,v0),Q(u1,v0),Q(u1,v1),Q(u0,v1)],WN[r.integers(3)],r.uniform(.45,.95))
                poly(c,[(X0,g0-(g0-t0)*.10),(X1,g1-(g1-t1)*.10),(X1,g1),(X0,g0)],('ff9a6a','ffd08a','7fa8ff')[k%3],.55)
        f=V(1.0,1.0); poly(c,[(vx-W*.05,vy+6),(vx+W*.05,vy+6),(vx+W*1.4,H+PY*1.5),(vx-W*1.4,H+PY*1.5)],'141a48')
        lin(c,0,vy,0,H,[(0,'4a4a96',.9),(.5,'1c2458',.3),(1,'0a0e2c',0)]); c.rectangle(-PX,vy+4,LW,H); c.fill()
        for k in range(8): u=.06*1.55**k; w=W*.010*u*3; y=vy+H*.42*u; y2=vy+H*.42*u*1.25; poly(c,[(vx-w,y),(vx+w,y),(vx+w*1.25,y2),(vx-w*1.25,y2)],'c8d0ff',.35)
    cm.put(fr,Y('w1',lambda:lay(bl)),.7)
    ly=H*V(.205,.25); gp=S*V(.27,.23); st=[ph_vis(t,[(50,56.0+k*.32),(57.8+k*.2,99)],.3,.35) for k in range(3)]
    def wire(c):
        c.move_to(-PX,ly-S*.13); c.curve_to(W*.3,ly-S*.045,W*.7,ly-S*.045,W+PX,ly-S*.13); c.set_line_width(4); col(c,'0c1030'); c.stroke()
        for k in range(3): X=cx+(k-1)*gp; c.move_to(X,ly-S*.075); c.line_to(X,ly-S*.04); c.stroke(); c.rectangle(X-14,ly-S*.056,28,14); c.fill(); c.arc(X,ly,S*.044,0,7); col(c,'39407a'); c.fill()
    cm.put(fr,Y('w2',lambda:lay(wire)),1)
    for k in range(3):
        x,y=cm.pt(cx+(k-1)*gp,ly)
        if st[k]>.02: glow(fr,x,y,S*.27,'ffc070',.55*st[k]*(1+.3*e)); dots_=cv2.circle(fr,(int(x),int(y)),int(S*.043*cm.z),tuple(int(v*(.25+.75*st[k])) for v in bgr('fff0c8')),-1,cv2.LINE_AA); glitter(fr,t,cx+(k-1)*gp*.6,vy+H*.08,H*.97,S*.03,S*.07,'ffc98a',46,.75*st[k],seed=k+2)
    gy=H*V(.835,.82); hh=S*V(.40,.42); ph=beat(t)*1.0; a=math.sin(math.pi*ph)
    def man(c):
        floor_shadow(c,34); u=0
        for k in (-1,1): lf=max(0,k*a)*5; tap(c,(k*4,-47),(k*4.2,-24-lf*.4),4.6,3.6,'171c33'); tap(c,(k*4.2,-24-lf*.4),(k*4,-2-lf),3.5,2.6,'171c33'); tap(c,(k*4,-1.4-lf),(k*4.6,-.8-lf),2.6,2.2,'0b0d1c')
        b=-abs(math.cos(math.pi*ph)); c.translate(0,b); smooth(c,[(-13,-80),(-4,-86),(4,-86),(13,-80),(13.5,-66),(12,-50),(13.5,-34),(-13.5,-34),(-12,-50),(-13.5,-66)]); col(c,'34447a'); c.fill(); c.move_to(0,-84); c.line_to(0,-35); c.set_line_width(.8); col(c,'222e5a'); c.stroke()
        tap(c,(-11.5,-79),(-15,-62),3.4,3,'2b3968'); tap(c,(-15,-62),(-14+2*a,-46),3,2.3,'2b3968'); tap(c,(11.5,-79),(16,-68),3.4,3,'2b3968'); tap(c,(16,-68),(11,-78),3,2.4,'2b3968')
        c.move_to(11,-70); c.line_to(9,-118); c.set_line_width(1.2); col(c,'9aa6d8'); c.stroke(); c.rectangle(-2.6,-90,5.2,7); col(c,'8a5a48'); c.fill(); c.save(); c.translate(0,-95); c.scale(6.4,7.4); c.arc(0,0,1,0,7); c.restore(); col(c,'17132a'); c.fill(); umbrella(c,6,-100,31,'8a2f48','c9485a')
    act(fr,cm,1.1,cx-S*V(.0,.0),gy,hh,man,rim='ffcf90',side=1,flip=True,a=.28); act(fr,cm,1.1,cx,gy,hh,man,rim='ffcf90',side=1); rain(fr,t,190,a=.42); return fr,e
# ---- 8 her window
def s_her(t):
    fr=base(); e=M.level(t); q=(t-61)/6.9; cm=Cam(1.12-.10*ez(q),dy=20-34*q,fx=W*V(.6,.5),fy=H*.55); cm.put(fr,Y('h0',lambda:sky(NT)),.05); cm.put(fr,Y('h1',lambda:lay(lambda c:city(c,H*1.0,91,'1c2766','28337a',WN,hmin=H*.2,hmax=H*.5,lit=.3))),.3); rain(fr,t,80,a=.25)
    wx,wy,ww,wh=W*V(.40,.12),H*V(.30,.46),S*V(.80,.82),S*V(.54,.62)
    def wall(c):
        x0=W*V(.30,-.1); c.rectangle(x0,-PY,LW,LH); lin(c,x0,0,W,0,[(0,'4a3a72',1),(1,'2a2352',1)]); c.fill(); r=np.random.default_rng(2)
        for j in range(int(LH/26)):
            for i in range(int(LW/64)):
                if r.random()<.30: c.rectangle(x0+i*64+(j%2)*32,-PY+j*26,58,21); col(c,('5a4884','3c3064','6a4f86')[r.integers(3)],.55); c.fill()
        c.rectangle(x0,-PY,12,LH); col(c,'8f86d0',.5); c.fill()
        c.rectangle(wx-22,wy-22,ww+44,wh+44); col(c,'1c1840'); c.fill(); c.rectangle(wx,wy,ww,wh); lin(c,0,wy,0,wy+wh,[(0,'ff9f6a',1),(.6,'ffc58a',1),(1,'e88a68',1)]); c.fill()
        c.rectangle(wx+ww*.66,wy+wh*.16,ww*.24,wh*.05); col(c,'b05a50'); c.fill(); [(c.rectangle(wx+ww*(.67+.035*k),wy+wh*(.16-.10-.02*(k%3)),ww*.027,wh*(.10+.02*(k%3))),col(c,('7a4a8a','d9604f','3f6fb0','f3e0b8')[k%4]),c.fill()) for k in range(6)]
        c.arc(wx+ww*.80,wy+wh*.52,ww*.07,3.1416,0); col(c,'fff0c0'); c.fill(); c.rectangle(wx+ww*.795,wy+wh*.52,ww*.01,wh*.48); col(c,'7a3f48'); c.fill()
        curtain(c,wx-6,wy,ww*.12,wh,'c2506a','a03e5e',1); curtain(c,wx+ww*.90,wy,ww*.12,wh,'c2506a','a03e5e',-1); c.rectangle(wx-40,wy+wh,ww+80,26); col(c,'6a5a9e'); c.fill(); c.rectangle(wx-40,wy+wh,ww+80,5); col(c,'ffcf9a'); c.fill()
    def curtain(c,x,y,w,h,h1,h2,sg):
        n=4
        for k in range(n): a=x+w*k/n; c.rectangle(a,y,w/n+1,h); col(c,h1 if k%2 else h2); c.fill()
    cm.put(fr,Y('h2',lambda:lay(wall)),1); hh=S*V(.60,.66); X=wx+ww*.34; base_y=wy+wh+hh*.30; ty=ph_vis(t,[(61.3,63.4),(64.2,66.2)])
    act(fr,cm,1,X,base_y,hh,lambda c:(coat(c,'she',0,1,seat=True,lean=-4,tilt=10+2*math.sin(t*.7),front=(16,-56),back=(14,-53),hair=(-3+math.sin(t),24),pal=dict(top='4f8f8a',top2='3a706e',leg='3a4470')),hand_phone(c,17,-57,1)),rim='fff0c0',side=1)
    def fgw(c):
        c.rectangle(wx-40,wy+wh+4,ww+80,24); col(c,'6a5a9e'); c.fill(); c.rectangle(wx-40,wy+wh+4,ww+80,5); col(c,'ffcf9a'); c.fill(); r=np.random.default_rng(3); c.rectangle(wx-46,wy+wh+30,ww+92,H*.02); col(c,'2a2350'); c.fill()
        bx=wx-20; c.rectangle(wx-52,wy+wh+28,ww+104,LH); lin(c,0,wy+wh,0,H,[(0,'3f3268',1),(1,'2a2352',1)]); c.fill()
        for k in range(26): X2=wx+ww*r.random(); c.arc(X2,wy+wh+20+r.random()*26,S*r.uniform(.010,.02),0,7); col(c,('3f7a6a','2f5f5a','ff8fa0','ffd28a')[k%4]); c.fill()
        c.rectangle(wx-10,wy+wh+44,ww+20,30); col(c,'8a4a48'); c.fill()
        X3=wx+ww*.80; u=S*.05; smooth(c,[(X3-u,wy+wh+4),(X3-u*.8,wy+wh-u*1.4),(X3,wy+wh-u*1.9),(X3+u*.8,wy+wh-u*1.3),(X3+u,wy+wh+4)]); col(c,'2a1c3a'); c.fill(); c.arc(X3-u*.15,wy+wh-u*2.2,u*.62,0,7); c.fill(); [poly(c,[(X3-u*.15+s*u*.55,wy+wh-u*2.4),(X3-u*.15+s*u*.5,wy+wh-u*3.1),(X3-u*.15+s*u*.08,wy+wh-u*2.7)],'2a1c3a') for s in (-1,1)]
    cm.put(fr,Y('h3',lambda:lay(fgw)),1); x,y=cm.pt(X+hh*.20,base_y-hh*.60); glow(fr,x,y,S*.17,BL,.6); bx,by=cm.pt(wx+ww*V(.30,.5),wy-S*V(.135,.16)); u=S*V(.27,.32)
    dyn(fr,bx,by+(1-ty)*20,u*1.6,u*1.1,lambda c:bubble(c,0,0,u,u*.46,'5a7ff0',hi='86a6ff',tail=-1),a=ty*.95); glow(fr,bx,by,u,BL,.35*ty); dots(fr,bx,by+(1-ty)*20,u*.055,u*.20,t,ty,h='ffffff',halo=2.6)
    motes(fr,t,12,'ffd9a0',size=3,a=.5); return fr,e
# ---- 9 mother's kitchen
def s_mom(t):
    fr=base(); e=M.level(t); q=(t-67.9)/9.7; cm=Cam(1.0+.11*ez(q),dx=V(30,24)-V(60,48)*q,fx=W*.55,fy=H*.5); fl=H*V(.86,.84); wx,wy,ww,wh=W*V(.40,.30),H*V(.13,.175),S*V(.42,.42),S*V(.25,.34)
    cm.put(fr,Y('m0',lambda:sky([(0,'0d1744'),(.5,'3a4490'),(1,'3a4490')])),.1); bokeh(fr,t,5,30,.1,.5,a=.5); rain(fr,t,110,a=.3)
    def rm(c):
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-PX,-PY,LW,LH); c.rectangle(wx,wy,ww,wh); lin(c,0,0,0,fl,[(0,'b8604a',1),(1,'e8955f',1)]); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
        r=np.random.default_rng(3); by=fl-S*.30
        for i in range(int(LW/46)):
            for j in range(4): c.rectangle(-PX+i*46,by-S*.17+j*42,42,38); col(c,('ffe0b0','f8cf98','ffd6a4')[r.integers(3)],.75); c.fill()
        for a in ((wx-14,wy-14,ww+28,14),(wx-14,wy+wh,ww+28,18),(wx-14,wy,14,wh),(wx+ww,wy,14,wh),(wx+ww/2-5,wy,10,wh)): c.rectangle(*a); col(c,'fff0d8'); c.fill()
        c.rectangle(-PX,fl,LW,H); lin(c,0,fl,0,H+PY,[(0,'9a5040',1),(1,'5a2a34',1)]); c.fill()
        X=W*V(.55,.52); c.rectangle(X,by,LW,fl-by); lin(c,0,by,0,fl,[(0,'5f8f8a',1),(1,'3f6a70',1)]); c.fill(); c.rectangle(X-12,by-12,LW,18); col(c,'fff0d8'); c.fill()
        for k in range(6): c.rectangle(X+20+k*S*.21,by+S*.05,S*.18,fl-by-S*.075); c.set_line_width(4); col(c,'86b4ac'); c.stroke()
        sx=W*V(.80,.80); c.rectangle(sx-S*.16,by-8,S*.32,fl-by+8); col(c,'f4e6d8'); c.fill(); c.rectangle(sx-S*.12,by+S*.09,S*.24,S*.12); col(c,'4a3a4a'); c.fill(); c.rectangle(sx-S*.16,by-14,S*.32,10); col(c,'3a2c3c'); c.fill(); [ (c.arc(sx+(k-1.5)*S*.06,by+S*.035,8,0,7),col(c,'c25a45'),c.fill()) for k in range(4)]
        jx=W*V(.06,.10); c.rectangle(jx-S*.06,H*V(.26,.44),S*.2,10); col(c,'7a3f38'); c.fill(); smooth(c,[(jx-S*.045,H*V(.27,.45)),(jx+S*.045,H*V(.27,.45)),(jx+S*.08,H*V(.27,.45)+S*.12),(jx+S*.075,H*V(.27,.45)+S*.30),(jx-S*.075,H*V(.27,.45)+S*.30),(jx-S*.08,H*V(.27,.45)+S*.12)]); lin(c,jx-S*.08,0,jx+S*.08,0,[(0,'35456f',1),(1,'5a6fb0',1)]); c.fill(); c.move_to(jx,H*V(.27,.45)+20); c.line_to(jx,H*V(.27,.45)+S*.29); c.set_line_width(4); col(c,'27345a'); c.stroke()
        for k in range(3): X2=W*V(.655,.60)+k*S*.12; c.rectangle(X2-3,-PY,6,PY+H*V(.10,.12)); col(c,'7a3f38'); c.fill()
    cm.put(fr,Y('m1',lambda:lay(rm)),1); by=fl-S*.30; sx=W*V(.80,.80); hh=S*V(.66,.62)
    act(fr,cm,1,W*V(.665,.60),fl+S*.05,hh*.95,lambda c:(floor_shadow(c,24,.4,'3a1420'),coat(c,'she',0,1,lean=5+1.2*math.sin(t*.9),tilt=6,front=(19,-58),back=(17,-55),hair=(-2,7),pal=dict(top='8a4a7a',top2='6d3866',leg='4a3a5e',leg2='3a2d4c',hair='8f8794',skin='c08064'))),rim='fff0c0',side=1)
    def ket(c):
        u=S*.062; smooth(c,[(-u*1.1,u*.7),(-u*1.15,-u*.2),(-u*.5,-u*.9),(u*.5,-u*.9),(u*1.15,-u*.2),(u*1.1,u*.7)]); lin(c,-u,0,u,0,[(0,'c23f3a',1),(1,'ff7a5a',1)]); c.fill(); c.move_to(u*.9,-u*.1); c.line_to(u*1.75,-u*.75); c.set_line_width(u*.3); col(c,'ff7a5a'); c.stroke(); c.arc(0,-u*.8,u*.85,3.5,5.93); c.set_line_width(u*.16); col(c,'3a2030'); c.stroke(); c.arc(0,-u*.98,u*.14,0,7); c.fill()
    x,y=cm.pt(sx-S*.02,by-S*.055); dyn(fr,x,y,S*.3,S*.3,ket); glow(fr,x,y+S*.05,S*.10,'6fa0ff',.5); steam(fr,t,x+S*.11,y-S*.06,S*.20,a=.25)
    for k in range(3):   # steam makes three dots
        v=ez((t-70.4-k*.35)/.8)*ez((77.2-t)/.8); glow(fr,x-S*.03+k*S*.085,y-S*.30-8*math.sin(t*1.5+k)+(1-v)*60,S*.055,'ffffff',.9*v)
    tx=W*V(.24,.26); ty=fl-S*.20
    act(fr,cm,1,W*V(.17,.16),fl+S*.05,hh,lambda c:(rrect(c,-12,-33,26,4,1.5),col(c,'7a3f38'),c.fill(),[(c.rectangle(a,-30,3,30),c.fill()) for a in (-10,9)],coat(c,'he',0,1,seat=True,lean=12,tilt=14,front=(24,-49),back=(21,-47),pal=dict(top='e8dcc8',top2='c9b8a8'))),rim='fff0c0',side=1)
    def tb(c):
        c.save(); c.translate(tx+S*.12,ty); c.scale(1,.13); c.arc(0,0,S*.24,0,7); c.restore(); col(c,'f4e0c0'); c.fill(); c.rectangle(tx+S*.105,ty,S*.03,fl+S*.05-ty); col(c,'7a3f38'); c.fill(); X=tx+S*.12; rrect(c,X-S*.03,ty-S*.055,S*.06,S*.055,8); col(c,'4f8f8a'); c.fill(); c.arc(X+S*.037,ty-S*.03,S*.016,0,7); c.set_line_width(6); col(c,'4f8f8a'); c.stroke()
    cm.put(fr,Y('m2',lambda:lay(tb)),1); 
    for k in range(3): x2,y2=cm.pt(W*V(.655,.60)+k*S*.12,H*V(.11,.13)); glow(fr,x2,y2,S*.16,'ffd890',.5+.2*e); cv2.circle(fr,(int(x2),int(y2)),int(S*.02),bgr('fff6d8'),-1,cv2.LINE_AA)
    return fr,e
# ---- 10 underdressed for the storm
def s_storm(t):
    fr=base(); e=M.level(t); q=(t-77.7)/3.7; cm=Cam(1.12-.05*q,dx=-30+60*q,dy=7*math.sin(t*2.1),fy=H*.7); fl=H*V(.80,.78)
    cm.put(fr,Y('o0',lambda:over(sky([(0,'060a1e'),(.4,'1b2a56'),(.7,'40507e'),(1,'40507e')]),cloud(W*.2,H*.42,W*1.1,H*.34,71,tones=('0e1636','22305c','3f5284','7488b4')),cloud(W*.95,H*.36,W*.9,H*.32,73,tones=('0e1636','22305c','3f5284','7488b4')))),.1,ox=-q*60)
    cm.put(fr,Y('o1',lambda:lay(lambda c:(city(c,H*V(.66,.62),77,'1a264e','24325c',('ffcf8a',),hmin=H*.02,hmax=H*.12,lit=.2),dashsea(c,H*V(.655,.615),'2a3c6c','0a1030',8,'9fb8e0',260)))),.35)
    def br(c):
        for X in (W*V(.18,.02),W*V(.86,1.04)):
            c.rectangle(X-16,-PY,32,fl+PY); lin(c,X-16,0,X+16,0,[(0,'2a3566',1),(1,'141b40',1)]); c.fill()
            for s in (-1,1):
                for k in range(1,9): c.move_to(X,-PY+k*34); c.line_to(X+s*k*S*.13,fl-S*.10); c.set_line_width(3.5); col(c,'2f3b70'); c.stroke()
        c.rectangle(-PX,fl-S*.105,LW,8); col(c,'46558e'); c.fill(); [ (c.rectangle(-PX+k*S*.06,fl-S*.10,5,S*.10),col(c,'2a3566'),c.fill()) for k in range(50)]
        c.rectangle(-PX,fl,LW,H); lin(c,0,fl,0,H,[(0,'333f74',1),(1,'0a0e26',1)]); c.fill(); c.rectangle(-PX,fl,LW,5); col(c,'8fa2dc',.7); c.fill()
    cm.put(fr,Y('o2',lambda:lay(br)),1); X=W*(V(.40,.40)+.10*q); hh=S*V(.56,.56)
    m=lambda c:(floor_shadow(c,26),coat(c,'he',0,1,ph=(t-77)*1.5,lean=17+3*math.sin(t*3),tilt=12,front=(9,-68),back=(6,-64),flap=6+3*math.sin(t*11),scarf='c9485a'))
    act(fr,cm,1,X,fl+S*.03,hh,m,rim='bcd0ff',side=1,flip=True,a=.22); act(fr,cm,1,X,fl+S*.03,hh,m,rim='bcd0ff',side=1)
    o=np.zeros((H//2,W//2,3),np.uint8); r=np.random.default_rng(2)
    for _ in range(320): x,y,v=r.random(3); X_=((x-t*(1.0+v*.5))%1.2-.1)*W/2; Y_=((y+t*(.9+v*.6))%1.1)*H/2; l=26+30*v; cv2.line(o,(int(X_),int(Y_)),(int(X_-l*.8),int(Y_+l*.75)),bgr('a9c0f0'),1,cv2.LINE_AA)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(o,(W,H)),alpha=.5),fr); return fr,e
# ---- 11 a paragraph cut down to hey
def s_msg(t):
    fr=base(); e=M.level(t); q=(t-81.4)/6.8; cm=Cam(1.12-.10*ez(q),fy=H*.7); fl=H*V(.79,.80); cm.put(fr,Y('p0',lambda:lay(lambda c:(c.rectangle(-PX,-PY,LW,LH),lin(c,0,0,0,fl,[(0,'070a24',1),(1,'1a2360',1)]),c.fill(),c.rectangle(-PX,fl,LW,H),lin(c,0,fl,0,H,[(0,'2a3678',1),(1,'070a22',1)]),c.fill()))),.3)
    bw,bh=S*V(1.12,.90),S*V(.50,.62); bx,by=W*V(.55,.5),H*V(.395,.34 if False else .40); n=V(5,6); lw=[.92,.86,.95,.80,.62,.70][:n]
    cut=min(1,max(0,(t-82.7)/1.9)); left=cut*(n-1); k3=ez((t-84.75)/.5); hey=ez((t-85.75)/.35); sh=ez((t-86.6)/.8); BH=bh*(1-.62*k3); BW=bw*(1-.52*hey)
    x,y=cm.pt(bx,by); glow(fr,x,y,S*.62,'5f86ff',.42+.18*e)
    def f(c):
        bubble(c,0,0,BW,BH,'3f68e8',hi='7fa2ff',tail=1); lh=bh*.82/n
        if hey<.99:
            for j in range(n):
                g=min(1,max(0,left-(n-1-j-0))) if j>0 else 0; k=1-g
                if k<=0: continue
                yy=(j-(n-1)/2)*lh*(1-k3)+0; r=np.random.default_rng(j); X=-bw*.42; end=-bw*.42+bw*.84*lw[j]*k*(1-.55*hey if j==0 else 1)
                while X<end-8: w=min(end-X,S*r.uniform(.05,.14)); rrect(c,X,yy-S*.013,w,S*.026,S*.013); col(c,'eef3ff',.92*(1-hey)); c.fill(); X+=w+S*.018
    dyn(fr,x,y,bw*1.15,bh*1.35,f,z=cm.z)
    if hey>.01: text(fr,'hey',font('title',int(S*.13)),x,y-S*.088,'ffffff',hey,shadow=.25)
    if hey>.5 and math.sin(t*7)>-.2: cxr=x+(S*.135 if hey>.5 else -bw*.40+bw*.84*lw[max(0,min(n-1,int(n-1-left+.99)))]*.9*(1-hey)); cv2.rectangle(fr,(int(cxr),int(y-S*.045+(0 if k3>.5 else (max(0,n-1-left)-(n-1)/2)*bh*.82/n))),(int(cxr)+6,int(y+S*.045+(0 if k3>.5 else (max(0,n-1-left)-(n-1)/2)*bh*.82/n))),(255,250,240),-1)
    for k in range(26):   # cut words fall as light
        t0=82.7+k*.075; v=(t-t0)/1.7
        if 0<v<1: r=np.random.default_rng(k+40); X=x+bw*(r.random()-.3)*.7; yy=y+bh*(.42-.7*min(1,(t0-82.7)/1.9))+v*v*S*.55; w=S*r.uniform(.03,.08); dyn(fr,X+v*40*(r.random()-.5),yy,w*2,w*2,lambda c:(c.rotate(v*(r.random()-.5)*3),rrect(c,-w/2,-S*.011,w,S*.022,S*.011),col(c,'cfdcff'),c.fill()),a=(1-v))
    px=W*V(.155,.26); gy=H*V(.93,.93); hh=S*V(.56,.60); addpoly(fr,[(x-bw*.4,cm.pt(0,fl)[1]),(x+bw*.4,cm.pt(0,fl)[1]),(x+bw*.6,H),(x-bw*.6,H)],'5f86ff',.22,14)
    act(fr,cm,1,px,gy,hh,lambda c:(floor_shadow(c,26),coat(c,'he',0,1,lean=1,tilt=-8,front=(14,-62),back=(12,-58)),hand_phone(c,15,-63,1)),rim='bcd0ff',side=1,k=1); motes(fr,t,18,'bcd0ff',size=3,a=.6); return fr,e
# ---- 12 two kitchens, one blue glow
def cell(c,x,y,w,h,wall,wall2,cab,f):
    c.rectangle(x-14,y-14,w+28,h+28); col(c,'0a0e2a'); c.fill(); c.rectangle(x,y,w,h); lin(c,0,y,0,y+h,[(0,wall,1),(1,wall2,1)]); c.fill(); c.rectangle(x,y+h*.93,w,h*.07); col(c,mix(cab,'0a0e2a',.5)); c.fill()
    u=min(w,h); m=lambda a:x+w*(a if f>0 else 1-a); R=lambda a,b,ww,hh,hc,al=1:(c.rectangle(m(a) if f>0 else m(a)-w*ww,y+h*b,w*ww,h*hh),col(c,hc,al),c.fill())
    R(.03,.36,.17,.57,mix(cab,'ffffff',.55)); R(.03,.55,.17,.008,'0a0e2a',.4); R(.175,.42,.012,.10,'0a0e2a',.5)
    R(.24,.10,.34,.17,cab); R(.408,.10,.006,.17,'0a0e2a',.4); R(.55,.60,.42,.33,cab); R(.53,.585,.46,.022,'e8e0f0'); [R(.57+.135*k,.65,.12,.24,mix(cab,'0a0e2a',.25)) for k in range(3)]
    R(.68,.12,.24,.26,'0d1640'); r=np.random.default_rng(int(x)); [ (c.arc(m(.70+.20*r.random()),y+h*(.15+.2*r.random()),2.5,0,7),col(c,'ffe0a0',.8),c.fill()) for _ in range(9)]; R(.797,.12,.008,.26,'e8e0f0'); R(.675,.375,.25,.014,'e8e0f0'); R(.86,.52,.05,.065,'c9485a'); 
def s_two(t):
    fr=base(); e=M.level(t); q=(t-88.1)/6.9; cm=Cam(1.13-.12*ez(q),fy=H*.40); cm.put(fr,Y('k0',lambda:sky(NT)),.05); cm.put(fr,Y('k1',lambda:stars(300,3,.9)),.05)
    cm.put(fr,Y('k2',lambda:lay(lambda c:city(c,H*1.0,95,'18225c','232e70',WN,hmin=H*.2,hmax=H*V(.62,.5),lit=.32))),.35)
    cw,ch=V(W*.375,W*.435),V(H*.56,H*.27); y0=V(H*.215,H*.50); xa,xb=V(W*.085,W*.035),V(W*.54,W*.53)
    def cs(c):
        for x,s in ((xa,0),(xb,1)): c.rectangle(x-30,y0-40,cw+60,LH); lin(c,0,y0,0,H,[(0,'1a2050',1),(1,'0a0e2a',1)]); c.fill(); windows(c,x-10,y0+ch+34,cw+20,H*.5,9,9,WN,s+3,.35); c.rectangle(x-44,y0-52,cw+88,16); col(c,'2f3a7a'); c.fill()
        cell(c,xa,y0,cw,ch,'2a4a72','35608a','2f5a86',1); cell(c,xb,y0,cw,ch,'6a3a5a','8a4a5e','a0525a',-1)
    cm.put(fr,Y('k3',lambda:lay(cs)),1); hh=ch*V(.80,.72); fy=y0+ch*.955; s=math.sin(t*.9)
    ax,bx=xa+cw*.47,xb+cw*.53
    act(fr,cm,1,ax,fy,hh,lambda c:(coat(c,'he',0,1,lean=2,tilt=10+2*s,front=(14,-61),back=(12,-58),pal=dict(top='e8dcc8',top2='c9b8a8')),hand_phone(c,15,-62,1)),rim='bcd4ff',side=1,k=1); act(fr,cm,1,bx,fy,hh*.95,lambda c:(coat(c,'she',0,-1,lean=2,tilt=-10-2*s,front=(-14,-59),back=(-12,-56),hair=(2,25),pal=dict(top='4f8f8a',top2='3a706e')),hand_phone(c,-15,-60,-1)),rim='bcd4ff',side=-1,k=1)
    for X,f,o in ((ax,1,0),(bx,-1,.6)):
        x,y=cm.pt(X+f*hh*.17,fy-hh*.64); glow(fr,x,y,hh*.55,BL,.36+.10*e); v=.55+.45*math.sin(t*1.7+o*4); a=ez((t-89.2-o)/.5)*(.45+.55*v); u=S*V(.17,.17); xx,yy=cm.pt(X+f*hh*.12,y0-S*V(.115,.10)); dyn(fr,xx,yy,u*1.6,u,lambda c:bubble(c,0,0,u,u*.46,'5a7ff0',hi='86a6ff',tail=-f),a=a); dots(fr,xx,yy,u*.055,u*.20,t+o,a,h='ffffff',halo=2.4)
    rain(fr,t,120,a=.28); return fr,e
# ---- 13 I'll go first
def s_roof(t):
    fr=base(); e=M.level(t); q=(t-95)/12.7; cm=Cam(1.10-.06*ez(q*1.4)+.05*ez((t-103)/4),dx=V(-60,-30)+V(120,60)*ez((t-101.5)/5),fx=W*.5,fy=H*.62); rf=H*V(.80,.80)
    cm.put(fr,Y('f0',lambda:sky([(0,'04071c'),(.35,'0d1a4a'),(.6,'2a3580'),(.78,'5f4f98'),(1,'8a5f9e')])),.05); cm.put(fr,Y('f1',lambda:stars(700,19,.75)),.05); cm.put(fr,Y('f2',lambda:over(cloud(W*.12,H*.66,W*.7,H*.12,101,tones=CT),cloud(W*.85,H*.65,W*.8,H*.15,103,tones=CT))),.12,ox=q*24)
    cm.put(fr,Y('f3',lambda:lay(lambda c:city(c,H*V(.84,.80),111,'202c70','2c387e',WN,hmin=H*.06,hmax=H*V(.26,.15),lit=.30))),.35)
    hxw,hyw=W*V(.80,.78),H*V(.47,.565)
    def tower(c):
        X=hxw; w=S*V(.26,.27); c.rectangle(X-w/2,hyw-S*.11,w,LH); lin(c,X-w/2,0,X+w/2,0,[(0,'1a2460',1),(1,'121a48',1)]); c.fill(); windows(c,X-w/2+8,hyw-S*.095,w-16,H*.7,5,14,WN,8,.30); c.rectangle(X-S*.028,hyw-S*.03,S*.056,S*.06); col(c,'ffcf8a'); c.fill(); c.arc(X,hyw-S*.002,S*.011,0,7); col(c,'2b1420'); c.fill(); smooth(c,[(X-S*.017,hyw+S*.03),(X-S*.014,hyw+S*.012),(X,hyw+S*.006),(X+S*.014,hyw+S*.012),(X+S*.017,hyw+S*.03)]); c.fill()
        city(c,H*V(.97,.90),115,'111846','182050',WN,hmin=H*.05,hmax=H*V(.17,.10),lit=.3)
    cm.put(fr,Y('f4',lambda:lay(tower)),.7); wx_,wy_=cm.pt(hxw,hyw,.7); got=ez((t-105.3)/.5); glow(fr,wx_,wy_,S*(.12+.10*got),'ffd28a',.6+.3*got)
    px=W*V(.20,.24)
    def rr(c):
        x1=W*V(.40,.50); c.rectangle(-PX*2,rf,x1+PX*2,LH); lin(c,0,rf,0,H,[(0,'222b5e',1),(1,'080b22',1)]); c.fill(); c.rectangle(-PX*2,rf-S*.03,x1+PX*2+14,S*.036); col(c,'39458a'); c.fill(); c.rectangle(-PX*2,rf-S*.03,x1+PX*2+14,4); col(c,'9fb2f0'); c.fill()
        X=W*V(.04,.00); [ (c.rectangle(X+a,rf-S*.24,8,S*.22),col(c,'10163c'),c.fill()) for a in (0,S*.05,S*.10)]; c.rectangle(X-12,rf-S*.40,S*.10+34,S*.17); lin(c,X,0,X+S*.12,0,[(0,'1a2150',1),(1,'2c3672',1)]); c.fill(); poly(c,[(X-20,rf-S*.40),(X+S*.10+30,rf-S*.40),(X+S*.05+5,rf-S*.47)],'141a42')
    cm.put(fr,Y('f5',lambda:lay(rr)),1); hh=S*V(.50,.50); br=math.sin(t*1.1); snt=102.95; up=ez((t-98)/1.2)
    ha=(13+1.5*up,-60-5*up+.4*br); th=ez((t-snt+.25)/.25)*ez((snt+1.6-t)/.6); ha=(ha[0]+4*th,ha[1]-13*th)
    act(fr,cm,1,px,rf-S*.028,hh,lambda c:(floor_shadow(c,22),coat(c,'he',0,1,lean=1-2*th,tilt=9*(1-ez((t-snt)/.5))-6*ez((t-snt)/.5),front=ha,back=(11,-57) if th<.05 else None,flap=2+1.5*math.sin(t*2.3),scarf='c9485a'),hand_phone(c,ha[0]+1,ha[1]-1,1)),rim='bcd4ff',side=1,k=1)
    x0,y0=cm.pt(px+hh*.19,rf-S*.028-hh*.72); glow(fr,x0,y0,hh*.40,BL,.55*(1-.5*ez((t-snt)/1)))
    def P(v): k=v*v*(3-2*v); return x0+(wx_-x0)*k,y0+(wy_-y0)*k-math.sin(math.pi*v)*H*V(.20,.075)
    typed=ez((t-100.6)/1.4) if not SNIP else ez((t-101.9)/.25); v=min(1,max(0,(t-snt)/2.4)); u=S*V(.30,.33)*(1-.62*v)
    if v<1:
        if v<=0: x,y=x0+S*V(.21,.21),y0-S*V(.13,.10)
        else: a,b=P(v); k=min(1,v*5); x,y=(x0+S*V(.21,.21))*(1-k)+a*k,(y0-S*V(.13,.10))*(1-k)+b*k
        for k in range(26):   # trail
            w=v-k*.018
            if w>0: a,b=P(w); a=a if w*5>1 else x0*(1-w*5)+a*w*5+S*.13*(1-w*5); glow(fr,a,b+6*math.sin(k+t*6),int(S*.05*(1-k/28)),'ffd9a0' if k%3 else 'ffffff',.55*(1-k/26))
        glow(fr,x,y,int(u*1.1),'7fa2ff',.45*typed); dyn(fr,x,y,u*1.5,u,lambda c:bubble(c,0,0,u,u*.36,'3f68e8',hi='7fa2ff',tail=-1 if v<=0 else 0),a=typed)
        if typed>.05: text(fr,'I miss you',font('story',int(S*V(.052,.058))),x,y-S*V(.052,.058)*.62*(1-.62*v),'ffffff',typed,scale=(1-.62*v),shadow=0)
    else:
        k=(t-snt-2.4)
        if k<1.3: cv2.circle(fr,(int(wx_),int(wy_)),int(S*.04+S*.16*ez(k/1.3)),bgr('ffe2a8'),2,cv2.LINE_AA) if k<.9 else None
        a=ez((t-106.1)/.5); uu=S*V(.17,.20); X,Yy=wx_-S*V(.02,.04),wy_-S*V(.20,.155 if False else .16); dyn(fr,X,Yy,uu*1.6,uu,lambda c:bubble(c,0,0,uu,uu*.46,'ffb27a',hi='ffd9a0',tail=1),a=a); dots(fr,X,Yy,uu*.055,uu*.20,t,a,h='ffffff',gh='ffe0a0',halo=2.6)
    motes(fr,t,18,'cfe0ff',size=3,a=.6,y0=.1,y1=.75); return fr,e
# ---- 15 the bridge at sunrise
def s_meet(t):
    fr=base(); e=M.level(t); q=(t-114.3)/9.3; cm=Cam(1.0+.16*ez(q),fy=H*V(.62,.66)); hz=H*V(.63,.62); fl=H*V(.80,.815); sx,sy,R=cx,H*V(.50,.545),S*V(.20,.22)
    cm.put(fr,Y('q0',lambda:sky(DW)),.05); x,y=cm.pt(sx,sy,.12); glow(fr,x,y,R*3.6,'ffd890',.55+.2*e); cv2.circle(fr,(int(x),int(y)),int(R),bgr('fff6d6'),-1,cv2.LINE_AA)
    cm.put(fr,Y('q1',lambda:over(cloud(W*.10,H*V(.60,.585),W*.7,H*V(.22,.12),121,tones=CD),cloud(W*.94,H*V(.60,.585),W*.7,H*V(.24,.13),124,tones=CD))),.15,ox=-q*20)
    cm.put(fr,Y('q2',lambda:lay(lambda c:(city(c,hz+4,131,'c07f9e','e09a9a',('fff0c0',),hmin=H*.03,hmax=H*V(.16,.09),lit=.22),dashsea(c,hz,'ffb894','6a4a8e',12,'fff0d0',240)))),.35); xx,yy=cm.pt(sx,hz,.3); glitter(fr,t,xx,yy+4,H,R*.6,R*1.5,'fff0c0',170,.85)
    gp=S*V(.25,.24); ly=H*V(.235,.245); arch=lambda X:ly-S*.085+((X-cx)/(W*V(.44,.62)))**2*S*V(.20,.18)
    def brg(c):
        c.move_to(-PX,arch(-PX)); [c.line_to(X,arch(X)) for X in range(-PX,W+PX+20,20)]; c.set_line_width(20); col(c,'5a3a70'); c.stroke()
        for k in range(-9,10): X=cx+k*S*.155; c.move_to(X,arch(X)); c.line_to(X,fl); c.set_line_width(3); col(c,'7a5088',.6); c.stroke()
        for k in (-1,0,1): X=cx+k*gp; c.move_to(X,arch(X)); c.line_to(X,ly-S*.04); c.set_line_width(4); col(c,'4a2f60'); c.stroke()
        c.rectangle(-PX,fl-S*.13,LW,8); col(c,'6a4680'); c.fill(); [ (c.rectangle(-PX+k*S*.05,fl-S*.13,4,S*.13),col(c,'6a4680',.8),c.fill()) for k in range(60)]
        c.rectangle(-PX,fl,LW,H); lin(c,0,fl,0,H+PY,[(0,'a06a8a',1),(.25,'5a3a6a',1),(1,'2a1c40',1)]); c.fill(); c.rectangle(-PX,fl,LW,6); col(c,'ffe0b0'); c.fill()
        for k in range(-14,15): c.move_to(cx+k*S*.12,fl+6); c.line_to(cx+k*S*.26,H+PY); c.set_line_width(2.5); col(c,'3a2550',.5); c.stroke()
    cm.put(fr,Y('q3',lambda:lay(brg)),1)
    for k in range(3): x,y=cm.pt(cx+(k-1)*gp,ly); dots(fr,x,y,S*.040,0.0001,t+k,1/3 if False else 1,h='fffdf0',gh='fff0b0',mode='hold',halo=4.0,e=e) if False else (glow(fr,x,y,S*.19,'ffe9a8',.55+.25*e),cv2.circle(fr,(int(x),int(y)),int(S*.040*cm.z),bgr('fffdf0'),-1,cv2.LINE_AA))
    g=ez((t-114.2)/3.9); m=1-ez((t-117.3)/.9); d=S*(V(.62,.44)*(1-min(1,(t-114.2)/3.9))+.0); hh=S*V(.50,.56); gy=fl+S*.035; wk=t<118.1; ph=(t-114)*1.75
    if wk:
        dd=max(d,0)+hh*.085; fs=lambda c:floor_shadow(c,22,.4,'3a1a40')
        act(fr,cm,1,cx-dd,gy,hh,lambda c:(fs(c),coat(c,'he',0,1,ph=ph,lean=5,tilt=-2,flap=2,scarf='c9485a')),rim='fff2c8',side=1,shade=('c0607a',.12)); act(fr,cm,1,cx+dd,gy,hh*.95,lambda c:(fs(c),coat(c,'she',0,-1,ph=ph+.4,lean=5,tilt=2,hair=(6,24),flap=-2)),rim='fff2c8',side=-1,shade=('c0607a',.12))
    else:
        k=ez((t-118.1)/.5); s=.8*math.sin(t*1.3)
        def hug(c): floor_shadow(c,34,.4,'3a1a40'); coat(c,'she',11.5-2.3*k,-1,lean=1+1.5*k,tilt=-5*k+s,hair=(4,25),front=(-13*k-3,-66),back=(-12,-60)); coat(c,'he',-11.5+2.3*k,1,lean=1+1.5*k,tilt=6*k+s,front=(3+14*k,-62),back=(12,-56),scarf='c9485a')
        act(fr,cm,1,cx,gy,hh,hug,rim='fff2c8',side=1,shade=('c0607a',.12))
    petals(fr,t,22,('ffd0c0','ffb0a8','ffffff'),wind=70,fall=30,size=9); motes(fr,t,16,'fff0c0',size=4,a=.7); return fr,e
# ---- 16 the table, not empty any more
def s_home(t):
    fr=base(); e=M.level(t); q=(t-120.5)/16; cm=Cam(1.14-.13*ez(q),fy=H*.62); wy=H*V(.68,.66); fl=H*V(.80,.80)
    cm.put(fr,Y('z0',lambda:sky(DW)),.05); x,y=cm.pt(cx,H*(.56-.10*q),.1); glow(fr,x,y,S*.8,'ffe0a0',.55); cv2.circle(fr,(int(x),int(y)),int(S*.10),bgr('fffbe6'),-1,cv2.LINE_AA); cm.put(fr,Y('z1',lambda:over(cloud(W*.15,H*.50,W*.6,H*.14,141,tones=CD),cloud(W*.88,H*.46,W*.55,H*.15,143,tones=CD))),.12,ox=q*40)
    cm.put(fr,Y('z2',lambda:lay(lambda c:(city(c,wy+60,41,'c58aa4','e0a0a0',('fff0c0',),hmin=H*.08,hmax=H*V(.24,.2),lit=.2),city(c,wy+60,44,'95628e','b0789a',('ffe7b0',),hmin=H*.05,hmax=H*.16,lit=.2)))),.3); xs=[cx+(k-1)*S*V(.30,.26) for k in range(3)]; py=H*V(.19,.22)
    def rm(c):
        panes(c,W*V(.05,.03),W*V(.95,.97),H*V(.07,.12),wy,V(5,3),h='5a3a5e'); c.rectangle(-PX,fl-H*.02,LW,H); lin(c,0,fl,0,H+PY,[(0,'c98a80',1),(1,'5a3450',1)]); c.fill(); pend(c,xs,py,'4a2c50')
        ty=H*V(.70,.69); x0,x1=cx-S*V(.62,.44),cx+S*V(.62,.44); poly(c,[(x0+S*.06,ty),(x1-S*.06,ty),(x1,ty+S*.05),(x0,ty+S*.05)],'e8b088'); c.rectangle(x0,ty+S*.05,x1-x0,S*.022); col(c,'9a5a50'); c.fill()
        for s,hh in ((-1,'ff8a7a'),(1,'4f8f8a')): X=cx+s*S*.25; rrect(c,X-S*.026,ty-S*.045,S*.052,S*.06,8); col(c,hh); c.fill(); c.arc(X+s*S*.032,ty-S*.018,S*.014,0,7); c.set_line_width(6); c.stroke()
        rrect(c,cx-S*.035,ty+S*.004,S*.07,S*.022,5); col(c,'2a2040'); c.fill()
    cm.put(fr,Y('z3',lambda:lay(rm)),1); ty=H*V(.70,.69)
    for X in xs: x,y=cm.pt(X,py+S*.02); glow(fr,x,y,S*.17,'fff0b0',.55+.25*e); cv2.circle(fr,(int(x),int(y)),int(S*.024),bgr('fffdf0'),-1,cv2.LINE_AA)
    for s in (-1,1): x,y=cm.pt(cx+s*S*.25,ty-S*.05); steam(fr,t+s,x,y,S*.14,a=.16,size=.025,sway=.03)
    x,y=cm.pt(cx,ty+S*.012); glow(fr,x,y,S*.07,'cfe0ff',.35); hh=S*V(.62,.62); sy_=H*V(.865,.86); s=math.sin(t*.8)
    def cp(c):
        seated(c,'he',-10.5,lean=2+s*.6,tilt=9,hands=((-15,-6),(7,-7))); seated(c,'she',10.5,lean=-6+s*.6,tilt=-13,hands=((-6,-7),(14,-5)),hair=(4+s,24))
        rrect(c,-40,2,80,6,2); col(c,'8a4a50'); c.fill(); [(c.rectangle(a,8,4,22),c.fill()) for a in (-35,31)]
    actors.PAL['he'].update(top='e8dcc8',top2='c9b8a8',hair='17132a'); actors.PAL['she'].update(top='4f8f8a',top2='3a706e',hair='2b1420')
    act(fr,cm,1,cx,sy_,hh,cp,rim='fff0c0',side=1,shade=('a04a68',.18)); x,y=cm.pt(W*.2,wy); addpoly(fr,[(W*.1,cm.pt(0,fl)[1]),(W*.9,cm.pt(0,fl)[1]),(W*1.1,H),(-W*.1,H)],'ffd8a0',.16,14); motes(fr,t,22,'fff0c0',size=4,a=.8); return fr,e
SC=[(10.3,s_sky),(18.5,s_sill),(28.05,s_train),(38.2,s_table),(48.2,s_bars),(54.35,s_stage),(61.0,s_street),(67.9,s_her),(77.6,s_mom),(81.3,s_storm),(88.1,s_msg),(94.95,s_two),(107.75,s_roof),(114.3,s_dawn),(121.3 if not VERT or not SNIP else 124,s_meet),(999,s_home)]
LY=Lyrics(L,skip=(0,1),base='fffaf0',hot='8fd0ff',y=H*V(.887,.40),size=V(76,100),maxw=V(.80,.86))
_cur=[None]; TT='Three Dots'
def frame(t):
    i=next(k for k,(b,_) in enumerate(SC) if t<b)
    if _cur[0]!=i: _L.clear(); _cur[0]=i
    fr,e=SC[i][1](t); b=SC[i][0]
    if i<len(SC)-1 and t>b-.3: n,_=SC[i+1][1](t); k=ez((t-b+.3)/.3); fr=cv2.addWeighted(fr,1-k,n,k,0)
    day=SC[i][1] in (s_dawn,s_meet,s_home); fr=grade(fr,e*(.2 if day else .5),bloom=-.18 if day else .16)
    if SNIP:
        a=ez((104.7-t)/.4); text(fr,"For the text you",font('story',72),cx,H*.175,'ffffff',a); text(fr,"never sent",font('story',72),cx,H*.175+84,'ffffff',a)
        if t<119.95: LY.draw(fr,t)
        cta(fr,t,120.0,TT)
    else:
        a=ez((4.3-t)/.5)
        if t<4.5: X=V(W*.255,cx); y0=H*V(.135,.09); f=font('title',V(176,160)); text(fr,'G9 Media presents',font('story',48),X,y0-66,'bcd4ff',a*ez((t+.2)/.3)); [text(fr,w,f,X,y0+j*V(160,150),h,a) for j,(w,h) in enumerate((('Three','fffaf0'),('Dots','ffd98f')))]
        LY.draw(fr,t); k=ez((t-130.4)/.8)
        if k>0: fr=cv2.convertScaleAbs(fr,alpha=1-.5*k); f=font('title',V(160,140)); text(fr,TT,f,cx,H*.30,'fffaf0',k); text(fr,'Created and produced by G9 Media',font('story',V(62,54)),cx,H*.30+V(210,190),'ffd98f',ez((t-130.9)/.7)); text(fr,'Subscribe for new songs',font('story',V(46,44)),cx,H*.30+V(300,270),'fffaf0',ez((t-131.4)/.7))
    logo(fr); f=ez((S1-t)/.8); return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__': main(frame,S0,S1)
