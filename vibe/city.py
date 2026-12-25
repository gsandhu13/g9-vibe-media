"""Reusable parts for rainy-city stories: side-view people in coats, phone with chat bubbles, typing dots, speech bubble, umbrella, train, street lamps, moon phases."""
from actors import *
import actors
def ph_vis(t,spans,i=.35,o=.55): return max([fade(t,a,b,i,o) for a,b in spans]+[0])
def dots(fr,x,y,r,gap,t,a=1,h='dfe8ff',gh='8fb4ff',mode='type',halo=4.2,e=0,vert=False,spd=1.15):
    """three typing dots; mode type = wave of light, hold = all lit and breathing"""
    if a<=.01: return
    for k in range(3):
        w=.35+.65*max(0,math.sin((t*spd-k*.17)*2*math.pi))**1.5 if mode=='type' else .92+.08*math.sin(t*1.6+k)
        X,Y_=(x,y+(k-1)*gap) if vert else (x+(k-1)*gap,y); Y_-=r*.22*w if mode=='type' else 0
        glow(fr,X,Y_,r*halo,gh,(.30+.45*w+.2*e)*a); q=int(r*1.4)+3; X,Y_=int(X),int(Y_)
        if q<X<W-q and q<Y_<H-q:
            roi=fr[Y_-q:Y_+q,X-q:X+q]; o=roi.copy(); cv2.circle(o,(q,q),int(r*(.90+.10*w)),tuple(int(v*(.70+.30*w)) for v in bgr(h)),-1,cv2.LINE_AA); cv2.addWeighted(o,a,roi,1-a,0,roi)
def rrect(c,x,y,w,h,r):
    r=min(r,w/2,h/2); c.new_sub_path(); c.arc(x+w-r,y+r,r,-1.5708,0); c.arc(x+w-r,y+h-r,r,0,1.5708); c.arc(x+r,y+h-r,r,1.5708,3.1416); c.arc(x+r,y+r,r,3.1416,4.7124); c.close_path()
def bubble(c,x,y,w,h,hh,a=1,tail=-1,hi=None):
    """speech bubble centred on x,y; tail -1 left, 1 right, 0 none"""
    r=h*.46
    if tail: s=tail; c.move_to(x+s*(w/2-r*.9),y+h*.30); c.curve_to(x+s*(w/2),y+h*.5,x+s*(w/2+h*.10),y+h*.56,x+s*(w/2+h*.20),y+h*.60); c.curve_to(x+s*(w/2-h*.1),y+h*.64,x+s*(w/2-h*.4),y+h*.56,x+s*(w/2-r*1.3),y+h*.42); c.close_path(); col(c,hh,a); c.fill()
    rrect(c,x-w/2,y-h/2,w,h,r)
    if hi: lin(c,0,y-h/2,0,y+h/2,[(0,hi,a),(1,hh,a)])
    else: col(c,hh,a)
    c.fill()
def phone(c,w,h,ui=None,body='0a0d22',scr='131b40',scr2='1b2658'):
    """centred phone, ui(c,w,h) draws inside the screen"""
    rrect(c,-w/2,-h/2,w,h,w*.13); col(c,body); c.fill(); rrect(c,-w/2,-h/2,w,h,w*.13); c.set_line_width(w*.012); col(c,'7f93d8',.8); c.stroke()
    m=w*.045; rrect(c,-w/2+m,-h/2+m,w-2*m,h-2*m,w*.095); lin(c,0,-h/2,0,h/2,[(0,scr2,1),(1,scr,1)]); c.fill_preserve(); c.save(); c.clip()
    if ui: ui(c,w-2*m,h-2*m)
    c.restore(); rrect(c,-w*.10,-h/2+m*1.7,w*.20,w*.035,w*.017); col(c,body); c.fill()
COAT={'he':dict(top='35456f',top2='27345a',leg='20263f',leg2='171c31',hair='17132a',skin='b87a5c',shoe='0e1020'),
      'she':dict(top='c25a45',top2='9c4238',leg='2b3354',leg2='20273f',hair='2b1420',skin='c98a6c',shoe='14101e')}
def coat(c,who,x=0,f=1,ph=None,lean=3,tilt=0,front=None,back=None,hair=(0,26),flap=0,scarf=None,seat=False,pal=None,y=0):
    """side view, winter coat. ph = steps (None = standing). front/back = hand targets. flap = wind on the coat hem. seat: sits on a stool (hip 30 high)"""
    P=dict(COAT[who]); P.update(pal or {}); c.save(); c.translate(x,y); he=who=='he'; T=34 if he else 32; hip=[0,-47.5 if he else -46]
    if seat: hip[1]=-31
    s=math.sin(math.pi*ph) if ph is not None else 0; q=math.cos(math.pi*ph) if ph is not None else 0
    if ph is not None: hip[1]+=-1.3*abs(q)+.6
    r=math.radians(lean*f); d=(math.sin(r),-math.cos(r)); n=(math.cos(r),math.sin(r)); A=lambda a,b:(hip[0]+n[0]*a+d[0]*b,hip[1]+n[1]*a+d[1]*b)
    def leg(i):
        k=1 if i else -1; dk=P['leg2'] if not i else P['leg']
        if seat: ft=(f*(15+3*k),-1.5); kn=(f*(17+1.5*k),-30); a=A(0,1); b=ft; tap(c,a,kn,5,4,dk); tap(c,kn,b,3.8,2.6,dk)
        else:
            ft=(k*12*s*f if ph is not None else k*2.6*f,-1.6-(max(0,k*q*(1 if True else 0))*5 if ph is not None else 0)); a=A(k*.8,0); kn,b=ik(a,ft,24,24,-f); tap(c,a,kn,4.8,3.7,dk); tap(c,kn,b,3.6,2.5,dk)
        smooth(c,[(b[0]-f*2.6,b[1]-1.4),(b[0]+f*1.5,b[1]-1.6),(b[0]+f*5.2,b[1]+.2),(b[0]+f*5.6,b[1]+1.7),(b[0]-f*2.6,b[1]+1.7)]); col(c,P['shoe']); c.fill()
    def arm(i):
        t=front if i else back; sh=A(.4*f,T-4.5); k=-1 if i else 1
        if t is None: t=(sh[0]+f*(k*10*s+1.5),sh[1]+27.5-abs(s)*1.5)
        e,h=ik(sh,t,15,14.5,f); tc=P['top'] if i else P['top2']; g=math.hypot(h[0]-e[0],h[1]-e[1]) or 1
        tap(c,h,(h[0]+(h[0]-e[0])/g*2.4,h[1]+(h[1]-e[1])/g*2.4),1.8,1.1,P['skin'])
        if i: tap(c,sh,e,3.9,3.5,P['top2']); tap(c,e,h,3.5,2.6,P['top2'])
        tap(c,sh,e,3.4,3.0,tc); tap(c,e,h,3.0,2.2,tc)
    if not he: hairshape(c,A,T,P,hair,f,tilt,back=True)
    arm(0); leg(0); leg(1)
    nk=A(0,T-1); hc=A(f*1.2,T+9.6); tap(c,nk,hc,2.4,2.1,mix(P['skin'],'3a2038',.22))
    hm=-13 if not seat else -5; fl=flap
    b=[A(-4.8*f,T-4),A(-1.4*f,T+1),A(2.2*f,T+.6),A(5.2*f,T-5),A(6.0*f,T-13),A(5.4*f,8),(A(6.4*f,hm)[0]-fl*.5,A(0,hm)[1]),(A(-6.6*f,hm)[0]-fl*1.6,A(0,hm-1)[1]-abs(fl)*.7),A(-5.4*f,6),A(-6.0*f,T-14)]
    smooth(c,b); col(c,P['top']); c.fill()
    c.move_to(*A(4.2*f,T-8)); c.curve_to(*A(4.6*f,16),*A(4.4*f,6),*A(4.6*f,hm+4)); c.set_line_width(.7); col(c,P['top2']); c.stroke()
    smooth(c,[A(-4.4*f,T-1),A(-3.4*f,T+3.4),A(3*f,T+2.8),A(4.6*f,T-1.6),A(0,T-3.4)]); col(c,scarf or P['top2']); c.fill()
    if scarf: 
        p=A(-3*f,T-1); c.move_to(*p); c.curve_to(p[0]-f*6-fl,p[1]+2,p[0]-f*9-fl*1.4,p[1]-3,p[0]-f*(14)-fl*1.8,p[1]+4+2*math.sin(fl)); c.set_line_width(3.6); col(c,scarf); c.stroke()
    head(c,A,T,P,who,f,tilt); arm(1); c.restore()
def hand_phone(c,x,y,f=1,h='bcd4ff'):
    """small lit phone; x,y = hand"""
    c.save(); c.translate(x+f*2.4,y-2.6); c.rotate(f*.28); rrect(c,-1.0,-4.2,2.0,8.4,.7); col(c,'0a0d22'); c.fill(); rrect(c,(-1.35 if f>0 else .35),-3.7,1.0,7.4,.3); col(c,h); c.fill(); c.restore()
def umbrella(c,x,y,r,h,h2,rib='ffffff'):
    c.move_to(x-r,y); c.curve_to(x-r*.94,y-r*.72,x-r*.4,y-r*.95,x,y-r*.97); c.curve_to(x+r*.4,y-r*.95,x+r*.94,y-r*.72,x+r,y)
    for k in range(6): a=x+r-2*r*k/6; b=a-2*r/6; c.curve_to(a-(a-b)*.25,y-r*.13,b+(a-b)*.25,y-r*.13,b,y)
    c.close_path(); lin(c,x-r,0,x+r,0,[(0,h,1),(1,h2,1)]); c.fill()
    for k in (-2,-1,0,1,2): c.move_to(x,y-r*.97); c.curve_to(x+k*r*.12,y-r*.8,x+k*r*.30,y-r*.45,x+k*r/3,y-r*.02); c.set_line_width(r*.012); col(c,rib,.28); c.stroke()
    c.move_to(x,y-r*.97); c.line_to(x,y-r*1.08); c.set_line_width(r*.03); col(c,h2); c.stroke()
def moonphase(c,x,y,r,p,h='f3ecd2',dk='2a3266',a=1):
    """p 0 new .. .5 full .. 1 new"""
    c.arc(x,y,r,0,7); col(c,dk,.55*a); c.fill(); k=math.cos(2*math.pi*p)
    c.save(); c.translate(x,y); s=1 if p<.5 else -1; c.scale(s,1); c.arc(0,0,r,-1.5708,1.5708)
    c.save(); c.scale(k if abs(k)>.01 else .01,1); 
    (c.arc_negative if k>0 else c.arc_negative)(0,0,r,1.5708,-1.5708); c.restore(); c.close_path(); col(c,h,a); c.fill(); c.restore()
def windows(c,x,y,w,h,nx,ny,win,seed,lit=.6,pad=.22,a=1):
    r=np.random.default_rng(seed); cw,ch=w/nx,h/ny
    for i in range(nx):
        for j in range(ny):
            if r.random()<lit: c.rectangle(x+cw*(i+pad),y+ch*(j+pad),cw*(1-2*pad),ch*(1-2*pad)); col(c,win[r.integers(len(win))],a*r.uniform(.6,1)); c.fill()
def steam(fr,t,x,y,h,n=7,a=.35,colr='ffffff',size=.05,sway=.06):
    for k in range(n): v=(t*.28+k/n)%1; r=S*size*(.4+v); glow(fr,x+S*sway*math.sin(v*5+k+t*.6)*v,y-v*h,int(r*1.6),colr,a*math.sin(math.pi*min(1,v+.05)))
