"""Reusable moving parts for the cinematic style: jointed characters (side/back view, hands and feet placed by target), palms, clocks, sea glitter, small per-frame patches."""
from cine import *
import cine
S=min(W,H)
def mix(a,b,k): return ''.join('%02x'%int(int(a[i:i+2],16)*(1-k)+int(b[i:i+2],16)*k) for i in (0,2,4))
def lay(fn): s,c=new(); fn(c); return arr(s)
def surf(w,h):
    s=C.ImageSurface(C.FORMAT_ARGB32,int(w),int(h)); c=C.Context(s); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); return s,c
def patch(w,h,fn):
    s,c=surf(w,h); fn(c); s.flush(); return np.frombuffer(s.get_data(),np.uint8).reshape(int(h),-1,4)[:,:int(w)].copy()
def paste(fr,p,x,y,a=1):
    x,y=int(round(x)),int(round(y)); h,w=p.shape[:2]; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
    if x1<=x0 or y1<=y0 or a<=0: return
    q=p[y0-y:y1-y,x0-x:x1-x]
    if a<1: q=cv2.convertScaleAbs(q,alpha=a)
    r=fr[y0:y1,x0:x1].copy(); fr[y0:y1,x0:x1]=comp(r,q)
def dyn(fr,x,y,w,h,fn,a=1,z=1):
    """draw with cairo straight on the frame: fn(c) works around (0,0)=centre of the patch, z = zoom"""
    if a<=.01 or w*z<2 or h*z<2: return
    paste(fr,patch(w*z,h*z,lambda c:(c.translate(w*z/2,h*z/2),c.scale(z,z),fn(c))),x-w*z/2,y-h*z/2,a)
def rimlight(p,rim,side,k=.9,r=3.5):
    a=p[...,3]; m=np.float32([[1,0,-side*r],[0,1,r*.55]]); sh=cv2.warpAffine(a,m,(p.shape[1],p.shape[0])); e=cv2.GaussianBlur(cv2.subtract(a,sh),(0,0),.8).astype(np.float32)/255*k*(a[...,None][...,0]/255)
    p[...,:3]=np.clip(p[...,:3]*(1-e[...,None])+np.array(bgr(rim))*e[...,None],0,255); return p
def act(fr,cm,d,x,y,h,fn,rim='ffc173',side=1,shade=None,wide=2.6,tall=1.75,flip=False,a=1,k=.9):
    """character group: (x,y)=ground point on the layer at depth d, h=height of a standing adult; fn(c) in units of 1/100 height"""
    X,Y=cm.pt(x,y,d); u=h/100*(1+(cm.z-1)*d); w,hh=h*wide*(1+(cm.z-1)*d),h*tall*(1+(cm.z-1)*d); gy=hh*.8
    def f(c): c.translate(w/2,gy); c.scale(u,u); fn(c)
    p=patch(w,hh,f)
    if shade:
        al=p[...,3:].astype(np.float32)/255; p[...,:3]=p[...,:3]*(1-shade[1])+np.array(bgr(shade[0]))*al*shade[1]
    p=rimlight(p,rim,side,k,max(1.5,u*.75))
    if flip:   # reflection
        p=cv2.resize(p[:int(gy)][::-1],None,fx=1,fy=.8); paste(fr,p,X-w/2,Y,a)
    else: paste(fr,p,X-w/2,Y-gy,a)
# ---------- people ----------
PAL={'he':dict(top='f1e3cc',top2='cdb9a6',leg='4a5a86',leg2='3a4870',hair='2a1a22',skin='b87a5c'),
     'she':dict(top='ff5f5a',top2='d93e54',leg='c98a6c',leg2='b87659',hair='3b1c24',skin='c98a6c')}
def tap(c,a,b,wa,wb,h):
    d=math.hypot(b[0]-a[0],b[1]-a[1]) or 1; n=((b[1]-a[1])/d,-(b[0]-a[0])/d); col(c,h)
    c.move_to(a[0]+n[0]*wa,a[1]+n[1]*wa); c.line_to(b[0]+n[0]*wb,b[1]+n[1]*wb); c.line_to(b[0]-n[0]*wb,b[1]-n[1]*wb); c.line_to(a[0]-n[0]*wa,a[1]-n[1]*wa); c.close_path(); c.fill()
    for p,w in ((a,wa),(b,wb)): c.arc(p[0],p[1],w,0,7); c.fill()
def ik(a,b,l1,l2,s):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1e-3
    if d>l1+l2-.05: k=(l1+l2-.05)/d; b=(a[0]+dx*k,a[1]+dy*k); dx,dy=b[0]-a[0],b[1]-a[1]; d=l1+l2-.05
    q=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-q*q)); return (a[0]+dx/d*q-dy/d*h*s,a[1]+dy/d*q+dx/d*h*s),b
def smooth(c,pts):
    n=len(pts); c.move_to((pts[0][0]+pts[-1][0])/2,(pts[0][1]+pts[-1][1])/2)
    for i in range(n):
        a,b=pts[i],pts[(i+1)%n]; m=((a[0]+b[0])/2,(a[1]+b[1])/2); x0,y0=c.get_current_point(); c.curve_to(x0+(a[0]-x0)*.66,y0+(a[1]-y0)*.66,m[0]+(a[0]-m[0])*.66,m[1]+(a[1]-m[1])*.66,*m)
    c.close_path()
def fig(c,who,x=0,face=0,hip=(0,-47),lean=0,tilt=0,hands=((-13,-46),(13,-46)),feet=((-4.5,-1.5),(4.5,-1.5)),elb=(1,-1),knee=(-1,1),hair=(0,26),skirt=(0,0),legs=True,jacket=None,pal=None):
    """face: 0 back view, 1 looking right, -1 looking left. hands/feet are targets, elbows and knees follow. hair = where the tips hang. skirt = (sway, extra flare)"""
    P=dict(PAL[who]); P.update(pal or {}); c.save(); c.translate(x,0); f=face; he=who=='he'
    r=math.radians(lean); d=(math.sin(r),-math.cos(r)); q=(math.cos(r),math.sin(r)); A=lambda s,n:(hip[0]+q[0]*s+d[0]*n,hip[1]+q[1]*s+d[1]*n)
    T=34 if he else 32; sw=(9.2 if he else 7) if f==0 else (2.6 if he else 2); hw=(3.9 if he else 3.6) if f==0 else 1.2
    sd=4.6 if he and f==0 else 2.6; sh=[A(-sw+(.9 if he and f==0 else 0),T-sd),A(sw-(.9 if he and f==0 else 0),T-sd)]; far=0 if f>=0 else 1
    def arm(i):
        e,h=ik(sh[i],hands[i],15,14.5,elb[i]); m0=((sh[i][0]+h[0])/2,(sh[i][1]+h[1])/2); dd=math.hypot(e[0]-m0[0],e[1]-m0[1]); lim=3.2 if f==0 and hands[i][1]>-75 else 99; e=(m0[0]+(e[0]-m0[0])*min(1,lim/(dd+1e-6)),m0[1]+(e[1]-m0[1])*min(1,lim/(dd+1e-6))); w=(3.0,2.5,1.8) if he else (2.4,2.0,1.45); dark=f!=0 and i==far
        t1=mix(P['top2'],'2a2040',.25) if dark else P['top2' if f==0 else 'top']; sk=mix(P['skin'],'2a2040',.25) if dark else P['skin']
        if he or jacket: tap(c,sh[i],e,w[0]+.5,w[1]+.7,jacket or t1); tap(c,e,(e[0]+(h[0]-e[0])*.25,e[1]+(h[1]-e[1])*.25),w[1]+.7,w[1]+.5,jacket or t1)
        else: tap(c,sh[i],e,w[0],w[1],sk)
        tap(c,(e[0]+(h[0]-e[0])*(.2 if he else 0),e[1]+(h[1]-e[1])*(.2 if he else 0)),h,w[1],w[2],sk); g=math.hypot(h[0]-e[0],h[1]-e[1]) or 1; tap(c,h,(h[0]+(h[0]-e[0])/g*2.6,h[1]+(h[1]-e[1])/g*2.6),1.9 if he else 1.55,1.0,sk)
    def leg(i):
        a=A(-hw if i==0 else hw,0); k,b=ik(a,feet[i],24,24,knee[i]); k=k if f else ((a[0]+b[0])/2+(-.7 if i==0 else .7),(a[1]+b[1])/2); lc=P['leg2'] if (i==far if f else i==0) else P['leg']
        if he: tap(c,a,k,5.3,4,lc); m=(k[0]+(b[0]-k[0])*.86,k[1]+(b[1]-k[1])*.86); tap(c,m,b,*((2.9,2.6,P['boot']) if P.get('boot') else (2,1.7,P['skin']))); tap(c,k,m,4,3.2,lc)
        else: tap(c,a,k,4.6,3,lc); tap(c,k,(k[0]+(b[0]-k[0])*.4,k[1]+(b[1]-k[1])*.4),3,2.75,lc); tap(c,(k[0]+(b[0]-k[0])*.4,k[1]+(b[1]-k[1])*.4),b,2.75,1.5,lc)
        ff=f*4.6 if f else (-1.2 if i==0 else 1.2); tap(c,(b[0],b[1]+.4-(.5 if P.get('boot') else 0)),(b[0]+ff*(1.2 if P.get('boot') else 1),b[1]+.8-(.2 if P.get('boot') else 0)),*((2.2,1.5) if P.get('boot') else (1.6,1.15)),P.get('boot') or (P['skin'] if he else lc))
    if f and not he: hairshape(c,A,T,P,hair,f,tilt,back=True)
    if f: arm(far)
    if legs: leg(far); leg(1-far)
    # neck
    nk=A(0,T-1); hc=A(f*1.2,T+9.6); tap(c,nk,hc,2.5 if he else 1.9,2.2 if he else 1.7,mix(P['skin'],'3a2038',.22))
    # body
    if he:
        b=[A(-sw-1.2,T-3),A(-2.4,T+.8),A(2.4,T+.8),A(sw+1.2,T-3),A(sw+.6,T-13),A(6.4 if f==0 else 5,8),A(7.4 if f==0 else 5.6,-4.5),A(0,-5.5),A(-7.4 if f==0 else -5.6,-4.5),A(-6.4 if f==0 else -4.6,8),A(-sw-.6,T-13)]
        if f: b=[A(-4.6,T-4),A(-1.5,T+.8),A(2,T+.5),A(5,T-5),A(5.6,T-13),A(5,6),A(5.8,-5),A(-5.6,-5),A(-4.6,6),A(-5.6,T-14)]
        smooth(c,b); col(c,P['top']); c.fill()
        for s0,s1 in ((-2.5,-3.8),(2.2,3.4)): c.move_to(*A(s0,T-9)); c.curve_to(*A(s0*.6,T-18),*A(s1,10),*A(s1*.8,-2)); c.set_line_width(.7); col(c,P['top2'],.8); c.stroke()
    else:
        g,fl=skirt; hem=hip[1]+21; wb=4.5
        up=[A(-sw+.4,T-3),A(-1.8,T+.3),A(1.8,T+.3),A(sw-.4,T-3),A(sw-1.2 if f==0 else 4.4,T-12),A(4.4,10),A(-4.4,10),A(-sw+1.2 if f==0 else -4,T-12)]
        if f: up=[A(-3.4,T-4),A(-1.2,T+.3),A(1.6,T),A(4.2,T-6),A(5.0,T-11),A(3.6,9),A(-3.6,9),A(-4,T-14)]
        smooth(c,up); col(c,jacket or P['skin']); c.fill()
        a1,a2=A(-wb-.3,13),A(wb+.3,13)
        bd=[A(-(sw-1.0 if f==0 else 4),T-10),A(0,T-12.5),A((sw-1.0 if f==0 else 4.9),T-10),A(4.6,12),A(-4.6,12)]; col(c,P['top']); c.move_to(*bd[0]); c.curve_to(*A(-2,T-13),*A(2,T-13),*bd[2]); c.line_to(*bd[3]); c.line_to(*bd[4]); c.close_path(); c.fill()
        if f==0: [(c.move_to(*A(s*(sw-1.6),T-9)),c.line_to(*A(s*(sw-2.6),T-1.5)),c.set_line_width(1.0),col(c,P['top']),c.stroke()) for s in (-1,1)]
        w0=11+fl; hem=hem if legs else hip[1]+2; L_,R_=(hip[0]-w0+g,hem),(hip[0]+w0+g,hem)
        c.move_to(*a1); hh=min(1,(hem-a1[1])/34); c.curve_to(a1[0]-3.5*hh,a1[1]+10*hh,L_[0]+3+g*-.3,hem-12*hh,*L_)
        n=5
        for k in range(n): x0=L_[0]+(R_[0]-L_[0])*k/n; x1=L_[0]+(R_[0]-L_[0])*(k+1)/n; c.curve_to(x0+(x1-x0)*.3,hem+2.4,x0+(x1-x0)*.7,hem+2.4,x1,hem+(.4 if k%2 else -.6))
        c.curve_to(R_[0]-3-g*.3,hem-12*hh,a2[0]+3.5*hh,a2[1]+10*hh,*a2); c.close_path(); col(c,P['top']); c.fill()
        for k in (.22,.5,.76): x1=L_[0]+(R_[0]-L_[0])*k; x0=a1[0]+(a2[0]-a1[0])*k; c.move_to(x0,a1[1]+5); c.curve_to(x0,a1[1]+14*hh,x1,hem-10*hh,x1,hem+.6); c.set_line_width(1.1); col(c,P['top2'],.75); c.stroke()
    if f==0: arm(0); arm(1)
    head(c,A,T,P,who,f,tilt)
    if f==0 and not he: hairshape(c,A,T,P,hair,0,tilt)
    if f: arm(1-far)
    c.restore()
def head(c,A,T,P,who,f,tilt):
    x,y=A(f*1.4,T+11); c.save(); c.translate(x,y); c.rotate(math.radians(tilt))
    if f==0:
        col(c,P['skin']); [(c.arc(s*6.1,1,1.4,0,7),c.fill()) for s in (-1,1)]
        c.save(); c.scale(6.4,7.4); c.arc(0,0,1,0,7); c.restore(); col(c,P['hair']); c.fill()
        if who=='he':
            for a in range(9): q=math.pi*(1.02+.96*a/8); c.arc(math.cos(q)*5.4,math.sin(q)*6-.6,2.5,0,7); c.fill()
    else:
        c.scale(f,1); c.move_to(-3.6,-6); c.curve_to(2,-8,5.6,-5.6,5.7,-1.8); c.line_to(7.3,.9); c.curve_to(7.4,1.7,6.2,1.7,6,2); c.curve_to(6.6,3.2,5.6,3.8,5.8,4.6); c.curve_to(5.6,7,3.2,7.2,.6,6.4); c.line_to(-3,5); c.close_path(); col(c,P['skin']); c.fill()
        c.move_to(3.2,-.5); c.curve_to(3.9,-1,4.7,-.9,5,-.4); c.set_line_width(.55); col(c,'2a1620'); c.stroke()   # closed, happy eye
        c.move_to(4.3,4.3); c.curve_to(4.9,4.5,5.4,4.2,5.7,3.8); c.set_line_width(.45); col(c,'7d3a3a'); c.stroke()
        c.move_to(5.6,-2.6); c.curve_to(6.4,-7.4,2,-9.4,-1.4,-8.6); c.curve_to(-6.8,-8,-7.8,-3.4,-6.8,1); c.curve_to(-6.4,4,-5,5.6,-3,5.4); c.curve_to(-2.4,3,-1.6,1.4,-.6,.8); c.curve_to(.8,-1,1.4,-3.2,5.6,-2.6); c.close_path(); col(c,P['hair']); c.fill()
        if who=='he':
            for a,b in ((4.2,-5.8),(1,-7.8),(-2.4,-7.8),(-5.4,-5.4),(-6.6,-2)): c.arc(a,b,2.2,0,7); c.fill()
        col(c,mix(P['skin'],'8a4a40',.25)); c.arc(-.9,1.6,1.3,0,7); c.fill()
    if P.get('cow'): cowhat(c,P,f)
    c.restore()
def cowhat(c,P,f):
    """cowboy hat in head coordinates"""
    a,b=P['cow'],P.get('cow2') or mix(P['cow'],'20102a',.35)
    if f: c.translate(-.6,-3.6); c.rotate(-.05)
    else: c.translate(0,-2.6)
    c.move_to(-6.6,0); c.curve_to(-7,-6,-5.4,-10.6,-3,-10.4); c.curve_to(-1,-10,.4,-8.8,2.4,-10); c.curve_to(5.2,-11,6.6,-6,6.4,0); c.close_path(); col(c,a); c.fill()
    c.rectangle(-6.7,-2.4,13.2,1.9); col(c,b); c.fill()
    c.move_to(-12.6,-2.6); c.curve_to(-8,1.6,8,1.6,12.8,-2.2); c.curve_to(9,3,-8,3.2,-12.6,-2.6); c.close_path(); col(c,mix(a,b,.25)); c.fill()
def hairshape(c,A,T,P,hair,f,tilt,back=False):
    x,y=A(f*-1.2,T+12); tx,ty=x+hair[0],y+hair[1]; r=6.6 if f==0 else 5.4; dx,dy=hair; n=math.hypot(dx,dy) or 1; p=(-dy/n,dx/n); q=lambda k,s:(x+dx*k+p[0]*s,y+dy*k+p[1]*s)
    c.move_to(*q(0,r)); c.curve_to(*q(.35,r+1.6),*q(.65,r-1.4),*q(.92,r-.6)); c.curve_to(*q(1.05,r-2),*q(1,2.4),*q(1.06,1.4)); c.curve_to(*q(.95,.4),*q(1.02,-1.6),*q(1.0,-2.6)); c.curve_to(*q(1.02,-4),*q(.88,-r),*q(.8,-r+.4)); c.curve_to(*q(.6,-r-1.4),*q(.35,-r+.6),*q(0,-r)); c.close_path(); col(c,P['hair']); c.fill()
    for s in (-3,0,3): c.move_to(*q(.12,s)); c.curve_to(*q(.4,s+1.4),*q(.6,s-1),*q(.88,s*.8)); c.set_line_width(.6); col(c,mix(P['hair'],'ff9a7a',.3),.7); c.stroke()
def seated(c,who,x,lean=0,tilt=0,hands=((-9,-6),(9,-6)),hair=(0,26)):
    """sitting, from behind: y=0 is the seat"""
    if who=='he':
        smooth(c,[(x-12,3),(x-12,-6),(x-7,-9),(x+7,-9),(x+12,-6),(x+12,3)]); col(c,PAL['he']['leg']); c.fill()
    else:
        smooth(c,[(x-17,3.5),(x-14,-5),(x-5,-11),(x+5,-11),(x+14,-5),(x+17,3.5)]); col(c,PAL['she']['top']); c.fill()
    fig(c,who,x,0,hip=(0,-3),lean=lean,tilt=tilt,hands=hands,hair=hair,legs=False,skirt=(0,-2) if who=='she' else (0,0))
def dance(c,b,gap=11,turn=True,pm=None,pw=None):
    """a couple dancing on the beat; b = beat count (float)"""
    s=math.sin(math.pi*b/2); bob=-abs(math.sin(math.pi*b))*1.6; ph=(b%16)-8; sp=turn and 0<=ph<4; st=1.8*math.sin(math.pi*b)
    if not sp:
        hy=-66+4*s; m=1.5*s
        fig(c,'he',pal=pm,x=-gap+2*s,face=1,hip=(1,-48+bob),lean=3+3*s,tilt=5*s,hands=((gap-1+m,hy+3),(gap-3+m,hy)),elb=(-1,-1),knee=(-1,-1),feet=((-5+st,-1.5-max(0,st)),(4-st,-1.5-max(0,-st))))
        fig(c,'she',pal=pw,x=gap+2*s,face=-1,hip=(-1,-46.5+bob),lean=-3+3*s,tilt=5*s,hands=((-gap+2+m,hy),(-gap-1+m,hy+3)),elb=(1,1),knee=(1,1),feet=((-4+st,-1.5-max(0,st)),(4-st,-1.5-max(0,-st))),hair=(5+4*s,25),skirt=(3*s,2+abs(s)*2))
    else:
        a=ph/4*2*math.pi; k=math.sin(math.pi*ph/4); f=(-1,0,1,0)[int((ph+.5)%4)]
        fig(c,'he',pal=pm,x=-gap-2,face=1,hip=(1,-48+bob),lean=2,tilt=-6,hands=((-7,-46),(gap+4,-101)),elb=(1,1),knee=(-1,-1),feet=((-5,-1.5),(4,-1.5)))
        fig(c,'she',pal=pw,x=gap+3,face=f,hip=(0,-45+bob),lean=4*math.sin(a),tilt=0,hands=((-8,-104),(13+4*k,-58)) if f==0 else (((-13-2*k,-58),(-8,-104)) if f==-1 else ((15,-58),(-8,-104))),elb=(-1,-1) if f==0 else ((1,-1) if f==-1 else (-1,-1)),knee=(-1,1) if f==0 else (-f*-1,-f*-1),feet=((-3,-1.5-1.2*k),(3.5,-1.5)),hair=(-14*math.sin(a+.6),22-4*k),skirt=(-3*math.sin(a),4+8*k))
def walkers(c,ph,run=0,gap=11,up=0,pm=None,pw=None):
    """two people walking/running away from the camera hand in hand; ph = steps"""
    for who,x,o in (('he',-gap,0),('she',gap,.5)):
        a=math.sin(math.pi*(ph+o)); b=-abs(math.cos(math.pi*(ph+o)))*(1.2+2.4*run); L=(-3.8,-1.5-max(0,a)*(5+13*run)); R=(3.8,-1.5-max(0,-a)*(5+13*run)); i=1 if who=='he' else 0; sg=1 if who=='he' else -1
        hj=(sg*gap*.93,-50-up+1.5*a+b); fr_=(-sg*(13+run*4),-50-run*10*max(0,a)-2*a); h=(fr_,hj) if who=='he' else (hj,fr_)
        fig(c,who,x+run*a*.8,0,pal=pm if who=='he' else pw,hip=(0,(-47 if who=='he' else -45)+b),lean=1.5*a,tilt=sg*(3-2*run),hands=h,feet=(L,R),knee=(1,-1) if run else (-1,1),hair=(3*math.sin(math.pi*ph*.5)+run*4*a,25-run*3),skirt=(2.5*a,2+run*3))
# ---------- things ----------
def palm(c,x,y,h,lean,dark,hi,seed=0,n=11,size=.30 if VERT else .52,w=.035):
    r=np.random.default_rng(seed); tx,ty=x+lean,y-h; w0,w1=h*w,h*w*.5
    B=lambda s:((1-s)**2*x+2*(1-s)*s*(x+lean*.15)+s*s*tx,(1-s)**2*y+2*(1-s)*s*(y-h*.55)+s*s*ty); L=[B(k/26) for k in range(27)]
    pl=[(p[0]-(w0+(w1-w0)*k/26)*(1+.10*(k%2)),p[1]) for k,p in enumerate(L)]; pr=[(p[0]+(w0+(w1-w0)*k/26)*(1+.10*(k%2)),p[1]) for k,p in enumerate(L)]; poly(c,pl+pr[::-1],dark)
    for k in range(1,26,2): c.move_to(pl[k][0]+w0*.3,L[k][1]); c.line_to(pr[k][0],L[k][1]-w0*.35); c.set_line_width(max(1,w0*.12)); col(c,hi,.35); c.stroke()
    for i in sorted(range(n),key=lambda i:-abs(i-(n-1)/2)):
        a=math.pi*(1.06+(-.14+1.16*i/(n-1)))+r.uniform(-.08,.08); l=h*size*r.uniform(.85,1.1); ex,ey=tx+math.cos(a)*l,ty+math.sin(a)*l*.62+l*.42; mx,my=tx+math.cos(a)*l*.55,ty+math.sin(a)*l*.75-l*.12
        Q=lambda s:((1-s)**2*tx+2*(1-s)*s*mx+s*s*ex,(1-s)**2*ty+2*(1-s)*s*my+s*s*ey); cc=dark if i%3 else mix(dark,hi,.35)
        for k in range(1,25):
            s=k/25; px,py=Q(s); qx,qy=Q(min(1,s+.04)); d=math.hypot(qx-px,qy-py) or 1; ux,uy=(qx-px)/d,(qy-py)/d; m=l*.30*math.sin(math.pi*min(1,s*.9+.12))**.7
            for sg in (-1,1):
                ex2,ey2=px+(ux*.62-uy*sg*.62)*m,py+(uy*.62+ux*sg*.62)*m+m*.38; c.move_to(px-ux*l*.012,py-uy*l*.012); c.line_to(ex2,ey2); c.line_to(px+ux*l*.018,py+uy*l*.018); c.close_path(); col(c,cc if sg*ux<0 or k%4 else mix(cc,hi,.5)); c.fill()
        c.move_to(tx,ty); c.curve_to(tx+(mx-tx)*.66,ty+(my-ty)*.66,ex+(mx-ex)*.66,ey+(my-ey)*.66,ex,ey); c.set_line_width(max(1.2,h*.006)); col(c,mix(cc,hi,.4)); c.stroke()
    for k in range(4): c.arc(tx+(k%3-1)*w1*.8,ty+w1*(.5+.7*(k//2)),w1*.62,0,7); col(c,mix(dark,'8a4a2a',.35)); c.fill()
def hand(c,ang,l,w,h,tail=.16):
    """clock hand; ang in turns, 0 = twelve"""
    a=ang*2*math.pi; d=(math.sin(a),-math.cos(a)); tap(c,(-d[0]*l*tail,-d[1]*l*tail),(d[0]*l,d[1]*l),w,w*.45,h)
def clockface(c,x,y,r,face=None,ring='2a2348',ink='2a2348',ticks=12,a=1):
    if face: c.arc(x,y,r,0,7); col(c,ring); c.fill(); c.arc(x,y,r*.9,0,7); col(c,face); c.fill()
    for k in range(ticks): q=k/ticks*2*math.pi; l=.17 if k%3==0 else .09; w=r*(.035 if k%3==0 else .02); c.move_to(x+math.sin(q)*r*.80,y-math.cos(q)*r*.80); c.line_to(x+math.sin(q)*r*(.80-l),y-math.cos(q)*r*(.80-l)); c.set_line_width(w*2); col(c,ink,a); c.stroke()
def glitter(fr,t,x,y0,y1,s0,s1,h,n=120,a=.8,seed=4):
    """light on water: twinkling dashes in a cone that widens towards the camera"""
    r=np.random.default_rng(seed); o=np.zeros((H//2,W//2,3),np.uint8)
    for _ in range(n):
        q=r.random()**1.5; u=r.normal(0,.5); p=r.random()*6.28; v=r.uniform(.8,2.2); b=math.sin(t*v+p)
        if b<=0: continue
        y=y0+(y1-y0)*q; X=x+u*(s0+(s1-s0)*q)+8*math.sin(t*.7+p); l=(5+34*q)*b; k=b; cv2.line(o,(int((X-l)/2),int(y/2)),(int((X+l)/2),int(y/2)),tuple(int(z*k) for z in bgr(h)),max(1,int(1+3*q)),cv2.LINE_AA)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(o,(W,H)),alpha=a),fr)
def petals(fr,t,n,hs=('ff6f7d','ffb0a0','ff8fb0'),seed=7,wind=60,fall=70,size=11,a=1,y0=0,y1=1):
    r=np.random.default_rng(seed)
    for i in range(n):
        x,y,p,q=r.random(4); X=(x*(W+200)+t*wind*(.5+q)+30*math.sin(t*1.3+p*6))%(W+200)-100; Y=H*y0+((y*H*(y1-y0)+t*fall*(.4+p))%(H*(y1-y0))); s=size*(.6+q); an=t*(1+p*2)+q*6; w=max(.18,abs(math.sin(t*1.7+p*9)))
        cv2.ellipse(fr,(int(X),int(Y)),(int(s),max(1,int(s*.55*w))),math.degrees(an),0,360,bgr(hs[i%len(hs)]),-1,cv2.LINE_AA)
def dashsea(c,y,top,bot,seed=1,hi=None,n=150):
    c.rectangle(-PX,y,W+2*PX,H+PY-y); lin(c,0,y,0,H+PY,[(0,top,1),(1,bot,1)]); c.fill(); r=np.random.default_rng(seed)
    for _ in range(n):
        q=r.random()**1.4; yy=y+3+q*(H+PY-y); x=r.uniform(-PX,W+PX); l=20+150*q; c.move_to(x,yy); c.curve_to(x+l*.3,yy-3*q-1,x+l*.7,yy-3*q-1,x+l,yy); c.set_line_width(1+3.4*q); col(c,hi or mix(top,'ffffff',.25),.10+.22*r.random()); c.stroke()
def scooter(c,ph,h1='38c7c0',h2='1f8f95',cream='ffe9c8'):
    """units as fig; wheels on y=0, looking right"""
    for x in (-24,27):
        c.arc(x,-8,8,0,7); col(c,'1c1830'); c.fill(); c.arc(x,-8,4.6,0,7); col(c,'cfc6d8'); c.fill()
        for k in range(5): a=ph+k*1.2566; c.move_to(x,-8); c.line_to(x+math.cos(a)*4.4,-8+math.sin(a)*4.4); c.set_line_width(.9); col(c,'6d6480'); c.stroke()
    smooth(c,[(-37,-20),(-30,-31),(-14,-33),(-4,-28),(-1,-14),(-6,-9),(-17,-10),(-24,-19),(-33,-14)]); col(c,h1); c.fill()
    c.move_to(-34,-21); c.curve_to(-26,-27,-14,-28,-6,-22); c.set_line_width(1.2); col(c,cream,.8); c.stroke()
    poly(c,[(-6,-10),(20,-10),(20,-13.5),(-6,-13.5)],h2)
    c.move_to(17,-10); c.curve_to(14,-22,21,-40,24,-50); c.line_to(28,-49); c.curve_to(26,-38,27,-26,26,-15); c.close_path(); col(c,h1); c.fill()
    c.move_to(26,-52); c.line_to(27,-8); c.set_line_width(2.4); col(c,h2); c.stroke(); c.move_to(20,-17.5); c.curve_to(22,-23,34,-22,36,-13); c.set_line_width(3.4); col(c,h1); c.stroke()
    c.arc(28.5,-46,3.4,0,7); col(c,'fff3c0'); c.fill(); c.move_to(26,-52); c.line_to(19,-56); c.set_line_width(2); col(c,'1c1830'); c.stroke()
    smooth(c,[(-33,-31),(-30,-36),(-14,-35.5),(0,-35),(1,-31),(-14,-30.5)]); col(c,'7a3b3a'); c.fill(); c.rectangle(-41,-22,5,4); col(c,'ff5a4a'); c.fill()
