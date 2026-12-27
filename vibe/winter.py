"""Reusable parts for snowy-town / New Year stories: people in winter coats (side `wc`, back `bk`, both can skate), paper star, confetti, fireworks, snow, gabled town, clock tower, pines, bulbs, streetcar, mittens, hanging follow sign."""
from actors import *
from city import rrect,steam,windows
import actors
def shade(c,w,a=.5,h='0a1030'): c.save(); c.scale(1,.13); rad(c,0,0,w,h,a); c.restore()
PW={'she':dict(top='f2ae35',top2='c67f28',leg='4a3f70',leg2='362d58',hair='3a1c22',skin='d39a78',hat='e0445c',hat2='b52f4c',mitt='e0445c',scarf='fff0dc',scarf2='e2cdb8',boot='fff6ea',boot2='d9cfe0'),
    'he':dict(top='41609f',top2='2d4478',leg='2b3150',leg2='1f2440',hair='1c1526',skin='b9805f',hat='77809f',hat2='59617f',mitt='2a3050',scarf='2fc27c',scarf2='1f9560',boot='39405e',boot2='262b45')}
def boot(c,x,y,f,P,skate=True,far=False,ang=0):
    """x,y = ankle; sole is 4 below, blade touches 6 below"""
    c.save(); c.translate(x,y); c.rotate(ang); b=P['boot2'] if far else P['boot']
    smooth(c,[(-f*2.6,-4.5),(f*2.2,-4.5),(f*2.4,-1),(f*5.6,.8),(f*5.8,2.8),(-f*3,2.8),(-f*3.2,0)]); col(c,b); c.fill()
    if skate:
        col(c,'c8d6ff' if not far else '8f9cd0'); c.set_line_width(.8); c.move_to(-f*3.8,4.8); c.line_to(f*5.4,4.8); c.curve_to(f*6.6,4.8,f*7,4,f*6.9,3.2); c.stroke(); [(c.move_to(f*q,2.6),c.line_to(f*q,4.8),c.stroke()) for q in (-2,3.6)]
    c.restore()
def beanie(c,P,pom=True,back=False):
    """in head coordinates, looking right"""
    if back: c.move_to(-7.3,.2); c.curve_to(-8,-12,8,-12,7.3,.2); c.close_path()
    else: c.move_to(-7.6,-.6); c.curve_to(-9.4,-12.5,5.8,-13.5,6.9,-3.6); c.close_path()
    col(c,P['hat']); c.fill()
    c.set_line_width(3.0); col(c,P['hat2'])
    if back: c.move_to(-6.4,-.4); c.curve_to(-3,1.0,3,1.0,6.4,-.4)
    else: c.move_to(-6.6,-1.2); c.curve_to(-3,-3,2,-4,6.0,-4.4)
    c.stroke()
    if pom: c.arc(-.8 if not back else 0,-12 if not back else -10.4,3.1,0,7); col(c,P['scarf']); c.fill(); c.arc(-1.6 if not back else -.8,-12.8 if not back else -11.2,1.5,0,7); col(c,'ffffff',.45); c.fill()
def scarftail(c,x,y,dx,dy,wv,h,h2,w=3.6):
    c.move_to(x,y); c.curve_to(x+dx*.3,y+dy*.3-3+wv,x+dx*.65,y+dy*.7+3-wv,x+dx,y+dy+wv); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_BUTT); col(c,h); c.stroke()
    n=math.hypot(dx,dy) or 1
    for k in (.78,.90): q=(x+dx*k,y+dy*k+wv*k*.4); c.move_to(q[0]-dy/n*w*.4,q[1]+dx/n*w*.4); c.line_to(q[0]+dy/n*w*.4,q[1]-dx/n*w*.4); c.set_line_width(.9); col(c,h2); c.stroke()
    c.set_line_cap(C.LINE_CAP_ROUND)
def wc(c,who,x=0,f=1,y=0,feet=None,hip=0,lean=4,tilt=0,front=None,back=None,hair=(-3,22),flap=0,tail=(-12,6),wv=0,skate=True,hat=True,pal=None,hem=-15,seat=False,scarf=True,smile=True):
    """side view, winter coat. feet = (far(x,y,ang), near(x,y,ang)) ankles, x forward. front/back = hand targets (x forward). tail = where the scarf tail flies"""
    P=dict(PW[who]); P.update(pal or {}); c.save(); c.translate(x,y); c.scale(f,1); he=who=='he'; T=34 if he else 32
    H0=[0,(-50 if he else -48.5)+hip-(3 if skate else 0)]
    if seat: H0[1]=-30
    r=math.radians(lean); d=(math.sin(r),-math.cos(r)); n=(math.cos(r),math.sin(r)); A=lambda a,b:(H0[0]+n[0]*a+d[0]*b,H0[1]+n[1]*a+d[1]*b)
    g=-6 if skate else -3; feet=feet or ((-2.5,g,0),(2.5,g,0))
    def leg(i):
        F=feet[i]; a=A(-.6 if i==0 else .8,1); k,b=ik(a,(F[0],F[1]-1),24,23.5,-1); dk=P['leg2'] if i==0 else P['leg']; tap(c,a,k,5,3.9,dk); tap(c,k,b,3.8,2.7,dk); boot(c,b[0],b[1]+1,1,P,skate,i==0,F[2])
    def arm(i):
        t=front if i else back; sh=A(.6,T-4.8); t=t or (sh[0]+(4 if i else -2),sh[1]+27); e,h=ik(sh,t,15,14.5,1); tc=P['top'] if i else P['top2']; q=math.hypot(h[0]-e[0],h[1]-e[1]) or 1; u=((h[0]-e[0])/q,(h[1]-e[1])/q)
        mt=P['mitt'] if i else mix(P['mitt'],'1a1430',.3); tap(c,h,(h[0]+u[0]*3.2,h[1]+u[1]*3.2),2.3,2.2,mt); tap(c,h,(h[0]+u[0]*1.6-u[1]*-2.2,h[1]+u[1]*1.6-u[0]*2.2),1.1,1.0,mt)
        if i: tap(c,sh,e,4.0,3.6,P['top2']); tap(c,e,h,3.6,2.8,P['top2'])
        tap(c,sh,e,3.5,3.1,tc); tap(c,e,h,3.1,2.4,tc); tap(c,(h[0]-u[0]*.6,h[1]-u[1]*.6),h,2.7,2.6,P['scarf'] if not he else P['top2'])
    if not he: hairshape(c,A,T,P,hair,1,tilt,back=True)
    arm(0); leg(0); leg(1)
    if scarf: q=A(-2.6,T-1); scarftail(c,q[0],q[1],tail[0],tail[1],wv,P['scarf2'],P['scarf'],3.4)
    tap(c,A(0,T-1),A(1.2,T+9),2.4,2.1,mix(P['skin'],'3a2038',.22)); hm=hem if not seat else -4
    b=[A(-4.8,T-4),A(-1.4,T+1),A(2.2,T+.6),A(5.2,T-5),A(6,T-13),A(5.6,8),(A(7.6,hm)[0]-flap*.4,A(0,hm)[1]),(A(-7.8,hm)[0]-flap*1.6,A(0,hm-1)[1]-abs(flap)*.7),A(-5.6,6),A(-6,T-14)]
    smooth(c,b); col(c,P['top']); c.fill_preserve(); c.save(); c.clip(); q=A(-7,0); lin(c,q[0]-2,0,q[0]+9,0,[(0,P['top2'],.85),(1,P['top2'],0)]); c.paint(); c.restore(); c.new_path()
    c.move_to(*A(3.6,T-7)); c.curve_to(*A(4.2,16),*A(4,6),*A(4.6,hm+3)); c.set_line_width(.7); col(c,P['top2']); c.stroke()
    for z in (20,12,4): c.arc(*A(2.4,z),.8,0,7); col(c,P['scarf'] if not he else 'cdd8f8'); c.fill()
    q=A(-2.6,3); rrect(c,q[0]-2.8,q[1]-1,5.4,1.3,.5); col(c,P['top2']); c.fill()
    hx_,hy_=A(1.4,T+11); head(c,A,T,P,who,1,tilt)
    c.save(); c.translate(hx_,hy_); c.rotate(math.radians(tilt)); 
    if hat: beanie(c,P,pom=not he)
    c.arc(3.4,2.6,1.5,0,7); col(c,'ff6a6a',.35); c.fill(); c.restore()
    if scarf: smooth(c,[A(-4.8,T-1),A(-4,T+4.4),A(3.4,T+3.8),A(5.4,T-.6),A(4,T-3.6),A(-2,T-3.8)]); col(c,P['scarf']); c.fill(); c.move_to(*A(-3.6,T+1.6)); c.curve_to(*A(-1,T+.2),*A(2,T+.2),*A(4.4,T+1.4)); c.set_line_width(.8); col(c,P['scarf2']); c.stroke()
    arm(1); c.restore()
def glide(ph,amp=1):
    """skating stride -> feet, hip bob, lean, hands. ph in strides"""
    s=math.sin(math.pi*ph); k=abs(s)**.8; push=(-(5+17*k)*amp,-6-6*k*amp,.45*k); hold=(3.5+1.5*k,-6,0); fe=(push,hold) if s>0 else (hold,push)
    return dict(feet=fe,hip=1.5+1.4*k,lean=9+4*k,front=(9-13*s,-60+5*abs(s)),back=(-3+15*s,-60+4*abs(s)))
def step(ph):
    s=math.sin(math.pi*ph); q=math.cos(math.pi*ph); return dict(feet=((-11*s,-3-max(0,-q)*4,.25*max(0,s)),(11*s,-3-max(0,q)*4,.25*max(0,-s))),hip=-1.2*abs(q)+1.4,skate=False,front=(4-11*s,-57),back=(1+11*s,-57))
def bk(c,who,x=0,y=0,hands=((-13,-48),(13,-48)),feet=((-4.2,-6),(4.2,-6)),hip=0,lean=0,tilt=0,skate=True,flap=0,hair=(0,20),tail=(5,20),wv=0,hat=True,pal=None,seat=False):
    """back view, winter coat"""
    P=dict(PW[who]); P.update(pal or {}); he=who=='he'; T=34 if he else 32; c.save(); c.translate(x,y); H0=(0,(-50 if he else -48.5)+hip-(3 if skate else 0)) if not seat else (0,-4); r=math.radians(lean); d=(math.sin(r),-math.cos(r)); n=(math.cos(r),math.sin(r)); A=lambda a,b:(H0[0]+n[0]*a+d[0]*b,H0[1]+n[1]*a+d[1]*b); sw=8.6 if he else 7.2
    if not seat:
        for i,s in ((0,-1),(1,1)):
            a=A(s*3.6,0); b=feet[i]; kn=((a[0]+b[0])/2+s*.8,(a[1]+b[1])/2); tap(c,a,kn,5,3.8,P['leg2'] if i==0 else P['leg']); tap(c,kn,(b[0],b[1]-2),3.8,3,P['leg2'] if i==0 else P['leg'])
            smooth(c,[(b[0]-3,b[1]-5),(b[0]+3,b[1]-5),(b[0]+3.1,b[1]+2.6),(b[0]-3.1,b[1]+2.6)]); col(c,P['boot']); c.fill()
            if skate: c.move_to(b[0],b[1]+2.6); c.line_to(b[0],b[1]+5.6); c.set_line_width(1.1); col(c,'c8d6ff'); c.stroke()
    def arm(i):
        s=-1 if i==0 else 1; sh=A(s*(sw-.6),T-5); e,h=ik(sh,hands[i],15,14.5,1 if i==0 else -1); q=math.hypot(h[0]-e[0],h[1]-e[1]) or 1; u=((h[0]-e[0])/q,(h[1]-e[1])/q)
        if hands[i][1]>-80: m0=((sh[0]+h[0])/2,(sh[1]+h[1])/2); dd=math.hypot(e[0]-m0[0],e[1]-m0[1])+1e-6; e=(m0[0]+(e[0]-m0[0])*min(1,3/dd),m0[1]+(e[1]-m0[1])*min(1,3/dd))
        tap(c,h,(h[0]+u[0]*3.2,h[1]+u[1]*3.2),2.4,2.3,P['mitt']); tc=P['top2'] if i==0 else P['top']; tap(c,sh,e,3.8,3.3,tc); tap(c,e,h,3.3,2.6,tc)
    arm(0); arm(1)
    hm=-15 if not seat else -3; fl=flap
    smooth(c,[A(-sw-1,T-4),A(-3,T+1),A(3,T+1),A(sw+1,T-4),A(sw+.6,T-14),A(7,9),(A(10,hm)[0]+fl,A(0,hm)[1]),A(0,hm-1.6),(A(-10,hm)[0]+fl,A(0,hm)[1]),A(-7,9),A(-sw-.6,T-14)]); col(c,P['top']); c.fill_preserve(); c.save(); c.clip(); lin(c,-12,0,4,0,[(0,P['top2'],.9),(1,P['top2'],0)]); c.paint(); c.restore(); c.new_path()
    c.move_to(*A(0,13)); c.line_to(A(0,hm)[0]+fl*.6,A(0,hm)[1]); c.set_line_width(.7); col(c,P['top2']); c.stroke(); rrect(c,A(0,15)[0]-6,A(0,15)[1]-1.2,12,2.4,1); col(c,P['top2']); c.fill()
    tap(c,A(0,T-1),A(0,T+9),2.8,2.4,P['skin'])
    c.save(); hc=A(0,T+11); c.translate(*hc); c.rotate(math.radians(tilt)); c.save(); c.scale(6.7,7.6); c.arc(0,0,1,0,7); c.restore(); col(c,P['hair']); c.fill(); c.restore()
    if not he: hairshape(c,A,T,P,hair,0,tilt)
    smooth(c,[A(-6.2,T-1.5),A(-5,T+4),A(5,T+4),A(6.2,T-1.5),A(0,T-3.6)]); col(c,P['scarf']); c.fill()
    if he or who=='she': q=A(2.4,T); scarftail(c,q[0],q[1],tail[0],tail[1],wv,P['scarf'],P['scarf2'],4.2)
    c.save(); c.translate(*hc); c.rotate(math.radians(tilt)); (beanie(c,P,pom=not he,back=True) if hat else None); c.restore(); c.restore()
# ---------- the star, confetti, snow ----------
def spts(x,y,r,rot=0,sx=1,k=.47): return [(x+math.sin(rot+i*math.pi/5)*(r if i%2==0 else r*k)*sx,y-math.cos(rot+i*math.pi/5)*(r if i%2==0 else r*k)) for i in range(10)]
def gstar(c,x,y,r,rot=0,sx=1,a=1,edge='fff3c0'):
    """folded gold paper star; sx = turn in the air (-1..1)"""
    sx=math.copysign(max(.34,abs(sx)),sx); p=spts(x,y,r,rot,sx); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); col(c,'f0b23c',a); c.fill_preserve(); c.set_line_width(r*.13); col(c,'f0b23c',a); c.stroke()
    T=('fff0b4','f3b843') if sx>0 else ('ffd878','d98f2a')
    for i in range(10): c.move_to(x,y); c.line_to(*p[i]); c.line_to(*p[(i+1)%10]); c.close_path(); col(c,T[(i+(1 if sx<0 else 0))%2] if i not in (0,1) else ('fffbe0','ffcf60')[i%2],a); c.fill()
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_line_width(max(1,r*.035)); col(c,edge,.8*a); c.stroke()
GH=('ffd56a','ffb93a','fff0b0','ffc9a0','ff8f9a')
def confetti(fr,t,n,seed=1,fall=150,wind=40,size=9,hs=GH,a=1,y0=0,y1=1,x0=0,x1=1,stars=.25):
    r=np.random.default_rng(seed); o=fr if a>=1 else fr.copy(); ww=(x1-x0)*W+120
    for i in range(n):
        x,y,p,q,v=r.random(5); d=.55+q; X=x0*W-60+(x*ww+t*wind*d+34*math.sin(t*(1.2+p)+p*9))%ww; hh=(y1-y0)*H+80; Y=y0*H-40+(y*hh+t*fall*d*(.7+.5*p))%hh; s=size*d*S/1080; an=t*(1.5+2*p)+q*6; fl=math.sin(t*(3+3*v)+p*9); b=.55+.45*abs(fl); h=tuple(int(z*b) for z in bgr(hs[i%len(hs)]))
        if p<stars: pts=spts(X,Y,s*1.25,an*.5,max(.2,abs(fl)))
        else: ca,sa=math.cos(an),math.sin(an); w,l=s*max(.18,abs(fl)),s*.62; pts=[(X+ca*u*w-sa*vv*l,Y+sa*u*w+ca*vv*l) for u,vv in ((-1,-1),(1,-1),(1,1),(-1,1))]
        cv2.fillPoly(o,[np.int32([(u*16,vv*16) for u,vv in pts])],h,cv2.LINE_AA,4)
    if a<1: cv2.addWeighted(o,a,fr,1-a,0,fr)
def snow(fr,t,n=150,h='e8f0ff',seed=2,wind=22,a=.9,big=1,y1=1):
    r=np.random.default_rng(seed); o=np.zeros((H//2,W//2,3),np.uint8)
    for _ in range(n):
        x,y,p,q=r.random(4); d=.3+q**2; X=(x*(W+80)+t*wind*(1+d)+22*math.sin(t*(.5+p)+p*20))%(W+80)-40; Y=((y*H*1.05+t*(38+95*d))%(H*1.05)); 
        if Y>H*y1: continue
        k=.35+.6*d if d<1 else .9; cv2.circle(o,(int(X*8),int(Y*8)),int(max(1.0,(1.0+3.1*d)*big*S/1080)*8),tuple(int(z*k) for z in bgr(h)),-1,cv2.LINE_AA,4)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(o,(W,H),interpolation=cv2.INTER_LINEAR),alpha=a),fr)
def flakes(fr,t,n=9,seed=4,h='ffffff',a=.35):   # big soft out-of-focus snow close to the camera
    r=np.random.default_rng(seed)
    for _ in range(n): x,y,p=r.random(3); X=(x*(W+300)+t*60*(1+p))%(W+300)-150; Y=(y*(H+300)+t*210*(.7+p))%(H+300)-150; glow(fr,X,Y,int(S*(.02+.022*p)),h,a)
def fireworks(fr,t,L,a=1):
    """L = [(x,y,R,t0,colour,seed)]: rocket, burst, falling sparks"""
    o=np.zeros((H//2,W//2,3),np.uint8); on=False
    for x,y,R,t0,h,sd in L:
        g=t-t0
        if -.55<g<0: k=(g+.55)/.55; y2=y+R*1.7*(1-k)**1.6; cv2.line(o,(int(x/2),int(y2/2)),(int(x/2),int((y2+R*.22*(1-k)+4)/2)),bgr('ffe0a0'),2,cv2.LINE_AA); on=True
        if not 0<=g<2.1: continue
        on=True; r=np.random.default_rng(sd); n=96; base=np.array(bgr(h),float); f=(1-g/2.1)**1.2; P=lambda q:(1-math.exp(-3.4*max(0,q)))
        glow(fr,x,y,int(R*1.5),h,.30*a*math.exp(-3*g)+.12*a*f)
        for k in range(n):
            an=k/n*6.283+r.uniform(-.05,.05); s=1-.55*(k%3)/2*r.uniform(.6,1); tw=1 if g<1 else .35+.65*(r.random()>.4)*abs(math.sin(g*22+k)); w=np.clip(base*(.52+.28*math.exp(-2.2*g))+70*math.exp(-8*g),0,255)*f*tw*(.30+.70*min(1,g/.32))
            q=lambda u:(x+math.cos(an)*s*R*P(u),y+math.sin(an)*s*R*P(u)+R*.20*u*u); A,B=q(g),q(g-.10-.05*g); cv2.line(o,(int(A[0]*4),int(A[1]*4)),(int(B[0]*4),int(B[1]*4)),tuple(int(z) for z in w),2 if R>S*.12 else 1,cv2.LINE_AA,3)
    if on: b=cv2.GaussianBlur(cv2.resize(o,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),3); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(b,(W,H)),alpha=1.1*a),fr); cv2.add(fr,cv2.convertScaleAbs(cv2.resize(o,(W,H)),alpha=a),fr)
# ---------- town ----------
def gables(c,y,seed,w0,w1,h0,h1,walls,roof,snowc,win,x0=None,x1=None,lit=.7,deep=None):
    """row of snowy gabled houses standing on y"""
    r=np.random.default_rng(seed); x=-PX if x0 is None else x0; x1=W+PX if x1 is None else x1
    while x<x1:
        w=r.uniform(w0,w1); h=r.uniform(h0,h1); wl=walls[r.integers(len(walls))]; rh=w*r.uniform(.42,.62); e=w*.07; y0=y-h
        if r.random()<.6: a=x+w*r.choice([.24,.72]); c.rectangle(a-w*.05,y0-rh*.98,w*.10,rh*.9); col(c,roof); c.fill(); rrect(c,a-w*.065,y0-rh*1.03,w*.13,w*.05,w*.02); col(c,snowc); c.fill()
        poly(c,[(x,y+(deep or H)),(x,y0),(x+w/2,y0-rh+e*.6),(x+w,y0),(x+w,y+(deep or H))],wl); c.move_to(x,y+(deep or H)); c.line_to(x,y0); c.line_to(x+w*.3,y0); c.line_to(x+w*.3,y+(deep or H)); c.close_path(); col(c,'000020',.10); c.fill()
        c.move_to(x-e,y0+e*.7); c.line_to(x+w/2,y0-rh); c.line_to(x+w+e,y0+e*.7); c.set_line_width(w*.075); col(c,roof); c.stroke(); c.move_to(x-e,y0+e*.7-w*.045); c.line_to(x+w/2,y0-rh-w*.045); c.line_to(x+w+e,y0+e*.7-w*.045); c.set_line_width(w*.065); col(c,snowc); c.stroke()
        nx=3 if w>w0*1.25 else 2; ww=w*.17; st=ww*2.1; ny=max(1,int(h/st))
        if r.random()<.8: c.arc(x+w/2,y0-rh*.30,ww*.42,0,7); col(c,win[0]); c.fill()
        for j in range(ny):
            for i in range(nx):
                X=x+w*(i+1)/(nx+1)-ww/2; Y=y0+st*.42+j*st; on=r.random()<lit; rrect(c,X,Y,ww,ww*1.3,ww*.12); col(c,win[r.integers(len(win))] if on else mix(wl,'0a1040',.45)); c.fill(); c.rectangle(X+ww*.46,Y,ww*.08,ww*1.3); c.rectangle(X,Y+ww*.58,ww,ww*.08); col(c,wl,.8); c.fill(); rrect(c,X-ww*.12,Y+ww*1.27,ww*1.24,ww*.16,ww*.07); col(c,snowc); c.fill()
        x+=w+r.uniform(-2,w0*.06)
def tower(c,x,y,h,wall,wall2,roof,snowc,face='fff1c4',win='ffd98f',ink='3a2748'):
    """clock tower, y = foot. returns nothing; clock centre = (x, y-.665h), radius .078h"""
    w=h*.21; P=lambda *q:[(x+a*h,y+b*h) for a,b in q]
    c.rectangle(x-w/2,y-h*.76,w,h*.76); lin(c,x-w/2,0,x+w/2,0,[(0,wall2,1),(.55,wall,1),(1,wall2,1)]); c.fill()
    for b in (-.28,-.54,-.785): c.rectangle(x-w*.58,y+b*h,w*1.16,h*.022); col(c,wall2); c.fill(); rrect(c,x-w*.59,y+b*h-h*.010,w*1.18,h*.013,h*.006); col(c,snowc); c.fill()
    for b in (-.16,-.42):
        for a in (-.045,.045): rrect(c,x+a*h-h*.016,y+b*h-h*.05,h*.032,h*.085,h*.016); col(c,win); c.fill()
    poly(c,P((-.125,-.79),(0,-1.0),(.125,-.79)),roof); poly(c,P((-.125,-.80),(0,-1.012),(.125,-.80),(.10,-.795),(.045,-.90),(.0,-.955),(-.05,-.87),(-.085,-.795)),snowc); c.move_to(x,y-h*1.0); c.line_to(x,y-h*1.055); c.set_line_width(h*.007); col(c,roof); c.stroke(); c.arc(x,y-h*1.06,h*.010,0,7); col(c,'ffd56a'); c.fill()
    clockface(c,x,y-h*.665,h*.082,face,wall2,ink)
def hands_(fr,cm,d,x,y,r,mn,ink='3a2748',lit=0,g='ffe2a0'):
    """clock hands; mn = minutes to twelve (0 = midnight)"""
    X,Yy=cm.pt(x,y,d); z=1+(cm.z-1)*d; r=r*z; glow(fr,X,Yy,int(r*(3.0+lit)),g,.45+.35*lit); dyn(fr,X,Yy,r*2,r*2,lambda c:(hand(c,-mn/720,r*.46,r*.075,ink),hand(c,-mn/60,r*.70,r*.05,ink),c.arc(0,0,r*.07,0,7),col(c,ink),c.fill()))
def pine(c,x,y,h,dk='17315a',md='234a78',sn='c9d8fb',seed=0):
    r=np.random.default_rng(seed); c.rectangle(x-h*.03,y-h*.1,h*.06,h*.1); col(c,'2a2040'); c.fill(); n=5
    for k in range(n):
        q=k/n; yb=y-h*.07-h*.80*q; w=h*.30*(1-q*.80); t=yb-h*.30*(1-q*.25); 
        def tier(yb,w,t):
            c.move_to(x,t); c.curve_to(x+w*.25,t+(yb-t)*.55,x+w*.6,yb-(yb-t)*.12,x+w,yb)
            m=5
            for j in range(m): a=x+w-2*w*j/m; b=a-2*w/m; c.curve_to(a-(a-b)*.2,yb+h*.028,b+(a-b)*.4,yb+h*.028,b,yb-(h*.004))
            c.curve_to(x-w*.6,yb-(yb-t)*.12,x-w*.25,t+(yb-t)*.55,x,t); c.close_path()
        tier(yb,w,t); lin(c,x-w,0,x+w,0,[(0,dk,1),(.7,md,1),(1,dk,1)]); c.fill()
        for s in (-1,1):
            c.move_to(x,t); c.curve_to(x+s*w*.25,t+(yb-t)*.55,x+s*w*.6,yb-(yb-t)*.12,x+s*w,yb); c.curve_to(x+s*w*.72,yb-h*.022,x+s*w*.50,yb-h*.02,x+s*w*.36,yb-(yb-t)*.36); c.curve_to(x+s*w*.2,yb-(yb-t)*.40,x+s*w*.1,yb-(yb-t)*.62,x,t+(yb-t)*.30); c.close_path(); col(c,sn,.95 if s>0 else .72); c.fill()
def swag(x0,y0,x1,y1,sag,n): return [(x0+(x1-x0)*k/n,y0+(y1-y0)*k/n+sag*4*(k/n)*(1-k/n)) for k in range(n+1)]
def wire(c,p,h='1a2048',w=3): c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.set_line_width(w); col(c,h); c.stroke()
def bulbs(fr,cm,d,p,t,hs=('ffd58a','ffd58a','ffb35a','fff0c0'),r=.007,e=0,g=5,a=1):
    for k,(x,y) in enumerate(p):
        X,Yy=cm.pt(x,y,d); b=.62+.38*math.sin(t*2.1+k*1.7); R=S*r*(1+(cm.z-1)*d); glow(fr,X,Yy+R*.8,int(R*g),hs[k%len(hs)],(.40+.30*b+.25*e)*a); cv2.circle(fr,(int(X),int(Yy+R*.8)),max(2,int(R)),bgr(mix(hs[k%len(hs)],'ffffff',.55)),-1,cv2.LINE_AA)
def snowbank(c,y,amp,seed,top,bot,edge='f2f6ff',n=9):
    r=np.random.default_rng(seed); p=[y+r.uniform(-amp,amp) for _ in range(n+1)]; xs=[-PX+LW*k/n for k in range(n+1)]
    def path():
        c.move_to(xs[0],p[0]); [c.curve_to(xs[k]+(xs[k+1]-xs[k])*.4,p[k],xs[k]+(xs[k+1]-xs[k])*.6,p[k+1],xs[k+1],p[k+1]) for k in range(n)]
    path(); c.line_to(W+PX,H+PY); c.line_to(-PX,H+PY); c.close_path(); lin(c,0,y-amp,0,min(H+PY,y+S*.5),[(0,top,1),(1,bot,1)]); c.fill(); path(); c.set_line_width(S*.006); col(c,edge,.75); c.stroke()
def lamppost(c,x,y,h,dk='1c2450',sn='dfe8ff'):
    c.rectangle(x-h*.012,y-h*.86,h*.024,h*.86); col(c,dk); c.fill(); rrect(c,x-h*.03,y-h*.05,h*.06,h*.05,h*.01); c.fill(); poly(c,[(x-h*.045,y-h*.96),(x+h*.045,y-h*.96),(x+h*.030,y-h*.86),(x-h*.030,y-h*.86)],'ffe6a8'); poly(c,[(x-h*.058,y-h*.96),(x,y-h*1.01),(x+h*.058,y-h*.96)],dk); rrect(c,x-h*.05,y-h*.995,h*.10,h*.022,h*.011); col(c,sn); c.fill(); c.rectangle(x-h*.002,y-h*.96,h*.004,h*.10); col(c,dk); c.fill()
def crowd(c,y,s,seed,sh,rim,n=None,x0=None,x1=None,up=.5,gap=None,arms=0,hats=True):
    """row of people from behind in hats; s = head radius*2; arms 0..1 raised"""
    r=np.random.default_rng(seed); x=-PX if x0 is None else x0; x1=W+PX if x1 is None else x1; i=0
    while x<x1:
        j=r.uniform(-.35,.25)*s; X=x; u=r.random(); hd=r.random(); w=r.uniform(.92,1.12); i+=1; x+=s*r.uniform(1.75,2.2)
        if gap and gap[0]<X<gap[1]: continue
        col(c,sh)
        if u<up:
            for m in (-1,1): g=.42+.5*(1-arms); c.move_to(X+m*s*.72*w,y+j+s*.35); c.curve_to(X+m*s*1.05,y+j-s*.2,X+m*s*(g+.35),y+j-s*.8,X+m*s*(g*.5),y+j-s*1.75); c.set_line_width(s*.30); c.stroke(); c.arc(X+m*s*(g*.5),y+j-s*1.85,s*.19,0,7); c.fill()
        c.arc(X,y+j-s*.70,s*.47*w,0,7); c.fill()
        if hats and hd<.62: c.save(); c.translate(X,y+j-s*.86); c.move_to(-s*.5*w,0); c.curve_to(-s*.55,-s*.75,s*.55,-s*.75,s*.5*w,0); c.close_path(); c.fill(); (c.arc(0,-s*.62,s*.16,0,7),c.fill()) if hd<.34 else None; c.restore()
        smooth(c,[(X-s*1.0*w,y+j+s*2.2),(X-s*.92*w,y+j+s*.35),(X-s*.35,y+j-s*.12),(X+s*.35,y+j-s*.12),(X+s*.92*w,y+j+s*.35),(X+s*1.0*w,y+j+s*2.2)]); c.fill(); c.rectangle(X-s*1.0*w,y+j+s*1.2,s*2*w,LH); c.fill()
        c.arc(X,y+j-s*.74,s*.50*w,3.7,5.7); c.set_line_width(s*.07); col(c,rim,.75); c.stroke(); c.move_to(X-s*.80*w,y+j+s*.18); c.curve_to(X-s*.55,y+j-.02*s,X-s*.45,y+j-s*.06,X-s*.34,y+j-s*.08); c.stroke(); c.move_to(X+s*.80*w,y+j+s*.18); c.curve_to(X+s*.55,y+j-.02*s,X+s*.45,y+j-s*.06,X+s*.34,y+j-s*.08); c.stroke()
def mitten(c,h,h2,cuff,sleeve,sleeve2,L=100,thumb=1):
    """open palm seen from above, fingers to the right, palm centre at 0,0, length about 1.5 L; thumb 1 = up side"""
    k=L/100; c.save(); c.scale(k,k*thumb)
    c.move_to(-1400,-66); c.line_to(-100,-50); c.line_to(-100,50); c.line_to(-1400,66); c.close_path(); lin(c,0,-55,0,58,[(0,sleeve,1),(1,sleeve2,1)]); c.fill()
    for q in (-150,-215,-290): c.move_to(q,-52); c.curve_to(q+14,-20,q+10,20,q-4,54); c.set_line_width(3); col(c,sleeve2,.7); c.stroke()
    c.move_to(-52,-40); c.curve_to(-40,-84,-6,-108,22,-100); c.curve_to(44,-92,36,-66,18,-52); c.curve_to(6,-42,2,-34,4,-20); c.line_to(-50,-10); c.close_path(); col(c,mix(h,h2,.45)); c.fill()   # thumb
    def palm(): c.move_to(-86,-42); c.curve_to(-40,-56,30,-56,66,-40); c.curve_to(104,-24,104,26,64,42); c.curve_to(26,58,-40,56,-86,42); c.close_path()
    palm(); lin(c,0,-55,0,58,[(0,h,1),(1,h2,1)]); c.fill_preserve(); c.save(); c.clip(); c.set_line_width(2.2); col(c,mix(h,'ffffff',.35),.35)
    for a in range(-90,110,13):
        for b in range(-56,60,12): c.move_to(a,b); c.line_to(a+6,b+5); c.line_to(a,b+10)
    c.stroke(); c.restore(); c.new_path()
    rrect(c,-116,-54,44,108,14); col(c,cuff); c.fill(); [(c.move_to(q,-48),c.line_to(q,48),c.set_line_width(3),col(c,'000000',.13),c.stroke()) for q in (-106,-96,-86)]
    c.restore()
def streetcar(c,w,h,body='c8364a',body2='8f2238',cream='fff0d8',win='ffe0a0',n=6,door=(.42,.58),opened=0):
    """generic streetcar side, top-left at 0,0. door = where the double door is (0..1); opened 0..1"""
    rrect(c,w*.03,0,w*.94,h*.13,h*.06); col(c,'e9efff'); c.fill(); rrect(c,0,h*.07,w,h*.80,h*.10); lin(c,0,h*.07,0,h*.87,[(0,cream,1),(.52,cream,1),(.53,body,1),(1,body2,1)]); c.fill(); c.rectangle(0,h*.50,w,h*.022); col(c,'ffd56a'); c.fill()
    a,b=door
    for k in range(n*2):
        x=w*(.025+.95*k/(n*2)); ww=w*.95/(n*2)*.86
        if x+ww>w*a-4 and x<w*b+4: continue
        rrect(c,x,h*.15,ww,h*.31,h*.03); lin(c,0,h*.15,0,h*.46,[(0,win,1),(1,'ffc36a',1)]); c.fill()
    X0,X1=w*a,w*b; c.rectangle(X0,h*.13,X1-X0,h*.72); lin(c,0,h*.13,0,h*.85,[(0,'fff0c4',1),(1,'ffbd66',1)]); c.fill()
def skirt(c,w,h):
    c.rectangle(w*.02,h*.86,w*.96,h*.05); col(c,'2a1a34'); c.fill()
    for q in (.10,.18,.80,.88): c.arc(w*q,h*.93,h*.065,0,7); col(c,'1a1430'); c.fill(); c.arc(w*q,h*.93,h*.03,0,7); col(c,'8c86b0'); c.fill()
def doors(c,w,h,door,o,body='c8364a',body2='8f2238'):
    X0,X1=w*door[0],w*door[1]; m=(X0+X1)/2; hw=(X1-X0)/2
    for s in (-1,1):
        x=(X0 if s<0 else m)+s*hw*.86*o; ww=hw; c.rectangle(x,h*.13,ww,h*.72); col(c,body); c.fill(); rrect(c,x+ww*.13,h*.17,ww*.74,h*.44,h*.03); col(c,'ffe9b8',.42); c.fill(); rrect(c,x+ww*.13,h*.17,ww*.74,h*.44,h*.03); c.set_line_width(4); col(c,body2); c.stroke(); c.rectangle(x,h*.13,ww,h*.72); c.stroke()
# ---------- follow sign ----------
def _play(c,x,y,r): rrect(c,x-r*1.35,y-r*.95,r*2.7,r*1.9,r*.5); col(c,'e5404f'); c.fill(); poly(c,[(x-r*.38,y-r*.5),(x-r*.38,y+r*.5),(x+r*.55,y)],'fff8e8')
def _cam(c,x,y,r): rrect(c,x-r,y-r,2*r,2*r,r*.55); c.set_line_width(r*.24); col(c,'ffb0a0'); c.stroke(); c.arc(x,y,r*.46,0,7); c.stroke(); c.arc(x+r*.55,y-r*.55,r*.14,0,7); col(c,'ffb0a0'); c.fill()
def followsign(fr,t,a,b,cx,cy,rows,w,h,kick=0,fs=None):
    """small painted board with bulbs that drops in on ropes. rows = [(icon None|'play'|'cam', text)...]; one row = one line, a row may be a list of pairs"""
    if not a<t<b: return
    q=(t-a)/.45; dp=1-math.exp(-5*q)*math.cos(5.2*q) if q<4 else 1; o=ez((b-t)/.32); y=cy-(cy+h)*(1-dp)-(1-o)*(cy+h); sw=.012*math.sin(t*2.4)
    def bd(c):
        for s in (-1,1): c.move_to(s*w*.38,-h*.5); c.line_to(s*w*.34,-H); c.set_line_width(5); col(c,'8a6a58'); c.stroke()
        rrect(c,-w/2+4,-h/2+8,w,h,h*.12); col(c,'050820',.45); c.fill(); rrect(c,-w/2,-h/2,w,h,h*.12); lin(c,0,-h/2,0,h/2,[(0,'7a4a3a',1),(1,'54303a',1)]); c.fill()
        for k in range(1,4): c.move_to(-w*.47,-h/2+h*k/4); c.curve_to(-w*.2,-h/2+h*k/4+3,w*.2,-h/2+h*k/4-3,w*.47,-h/2+h*k/4); c.set_line_width(2); col(c,'3a1f2c',.55); c.stroke()
        rrect(c,-w*.48,-h/2+9,w*.96,h*.10,h*.05); col(c,'f2f6ff'); c.fill(); rrect(c,-w/2+10,-h/2+10,w-20,h-20,h*.09); c.set_line_width(3); col(c,'ffd56a',.7); c.stroke()
    p=patch(w+40,H+h,lambda c:(c.translate(w/2+20,H+h/2-20),c.rotate(sw),bd(c))); paste(fr,p,cx-w/2-20,y-H-h/2+20)
    n=len(rows); fs=fs or int(h*.24)
    def wd(row,j,z): f=font('story',int(z*(1.0 if j==0 and n>1 else .92))); return sum(f.getlength(tx)+(z*1.75 if ic else 0) for ic,tx in row)+z*.9*(len(row)-1)
    while max(wd(r_,j,fs) for j,r_ in enumerate(rows))>w*.90: fs-=1
    for j,row in enumerate(rows):
        yy=y+(j-(n-1)/2)*h*.36+h*.03; f=font('story',int(fs*(1.0 if j==0 and n>1 else .92))); cells=row; W_=sum(f.getlength(tx)+(fs*1.75 if ic else 0) for ic,tx in cells)+fs*.9*(len(cells)-1); x=cx-W_/2
        for ic,tx in cells:
            if ic: dyn(fr,x+fs*.62,yy+fs*.06,fs*2,fs*2,lambda c:(_play if ic=='play' else _cam)(c,0,0,fs*.43)); x+=fs*1.5
            text(fr,tx,f,x,yy-fs*.62,'fff6e0' if j or n==1 else 'ffd98f',anchor='l',shadow=.5); x+=f.getlength(tx)+fs*.9+(fs*.25 if ic else 0)
    m=int(w/62)
    for k in range(m+1):
        for s in (-1,1): X=cx-w/2+w*k/m; Yy=y+s*h/2+(X-cx)*sw; b_=.6+.4*math.sin(t*9+k*2.1+s); glow(fr,X,Yy,24,'ffc35a',.55*b_+.3*kick); cv2.circle(fr,(int(X),int(Yy)),5,bgr('fff0c0'),-1,cv2.LINE_AA)
