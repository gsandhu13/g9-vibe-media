# Tooth-brushing kit: big smiling faces with teeth, toothbrushes, tooth friends, bathroom counter, bedroom, bubble wipes.
from abckit import *
def hill(c,y,amp,w,ph,h):
    c.move_to(-40,1200)
    for x in range(-40,1981,30): c.line_to(x,y+amp*math.sin(x/w+ph))
    c.line_to(1980,1200); c.close_path(); col(c,h); c.fill()
BC={'bunny':('ff7fae','ffd3e4'),'panda':('2fb5ae','c9f3ef'),'bear':('ff9a3c','ffe2c0')}   # brush colour, light
def sky(c,a,b,y=760):
    g=C.LinearGradient(0,0,0,y); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
def brush(c,x,y,s,h,lt,rot=0,flip=1,paste=0,hl=430,fc_=None):
    """toothbrush; origin = middle of the head, handle to the right, bristles up (flip=-1: down). paste 0..1 = tiny dot"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s*flip)
    for k in range(9): box(c,-62+k*14,-56,12,44,5,('ffffff',lt)[k%2])
    limb(c,70,0,140,0,20,h); limb(c,140,0,hl,0,36,h); limb(c,170,-6,hl-20,-6,8,lt); box(c,-76,-20,152,40,20,h)
    if paste>.01: ell(c,0,-62,26*paste,18*paste,'7fe0c8'); ell(c,2,-74*1.0,13*paste,11*paste,'7fe0c8'); ell(c,-8,-66,7*paste,4*paste,'e2fff7')
    if fc_ is not None: c.save(); c.translate(250,0); c.scale(1,flip); face(c,*fc_,12,-3,4.5,0); c.restore()
    c.restore()
def foam(c,pts,r,t,a=1):
    for k,(x,y) in enumerate(pts): rr_=r*(.7+.5*((k*37)%10)/10)*(1+.12*math.sin(t*5+k)); circ(c,x,y,rr_,('ffffff','e9fbff')[k%2]); circ(c,x-rr_*.3,y-rr_*.3,rr_*.22,'ffffff')
FACE={'bunny':(20,40,34),'panda':(27,42,33),'bear':(25,40,34)}     # mouth top y, half width, depth
def grin(c,k,t,op=1,hl=None,glow=0):
    """open smile with top and bottom teeth, in head units. hl: top, bot, front, back"""
    y0,w,d=FACE[k]; d*=.35+.65*op; w*=.85+.15*op
    def D(e=0): c.move_to(-w-e,y0-e); c.curve_to(-w*.5,y0+3-e,w*.5,y0+3-e,w+e,y0-e); c.curve_to(w+e,y0+d*.75,w*.6,y0+d+e,0,y0+d+e); c.curve_to(-w*.6,y0+d+e,-w-e,y0+d*.75,-w-e,y0-e); c.close_path()
    c.set_line_join(C.LINE_JOIN_ROUND); D(1.2); col(c,'7a2745'); c.fill(); c.save(); D(); c.clip(); col(c,'a8385a'); c.paint(); ell(c,0,y0+d*.86,w*.55,d*.36,'ff8fa3')
    tw=w*1.86/6; g=.5+.5*math.sin(t*4); LIT=mh('ffffff','9be4ff',.35+.5*g)
    for j in range(6):
        x=-w*.93+j*tw; q=(j-2.5)/2.5; lit=hl=='top' or (hl=='front' and j in(2,3)) or (hl=='back' and j in (0,5)); hh=d*(.40-.10*q*q)
        box(c,x+.5,y0-4,tw-1,hh+6,min(5,tw*.38),LIT if lit else 'ffffff')
    bw=w*1.16/4
    for j in range(4):
        x=-w*.58+j*bw; q=(j-1.5)/1.5; lit=hl=='bot' or (hl=='front' and j in(1,2)) or (hl=='back' and j in (0,3)); hh=d*.25; yb=y0+d*(1-.13*q*q)+.5
        box(c,x+.5,yb-hh,bw-1,hh+7,min(4.5,bw*.36),LIT if lit else 'f7fbff')
    c.restore()
def wink(c,k,q):
    if q<=0: return
    ex,ey,h,ln={'bunny':(26,-6,'f3dcc3','2b2140'),'panda':(29,-10,'3a3f55','ffffff'),'bear':(29,-12,'b9744a','2b2140')}[k]
    circ(c,ex,ey,12.5,h); c.new_sub_path(); c.arc(ex,ey+6,11,1.12*pi,1.88*pi); c.set_line_width(4.6); c.set_line_cap(C.LINE_CAP_ROUND); col(c,ln); c.stroke()
def happy(c,k):
    ex,ey,h,ln={'bunny':(26,-6,'f3dcc3','2b2140'),'panda':(29,-10,'3a3f55','ffffff'),'bear':(29,-12,'b9744a','2b2140')}[k]
    for q in (-1,1): circ(c,q*ex,ey,12.5,h); c.new_sub_path(); c.arc(q*ex,ey+6,11,1.12*pi,1.88*pi); c.set_line_width(4.6); c.set_line_cap(C.LINE_CAP_ROUND); col(c,ln); c.stroke()
def nightcap(c,k,h,t):
    y={'bunny':-34,'panda':-44,'bear':-44}[k]; sw=5*math.sin(t*2)
    c.move_to(-54,y+4); c.curve_to(-50,y-60,10,y-84,62,y-56); c.curve_to(92,y-40,104+sw,y-8,108+sw,y+12); c.curve_to(80,y-20,62,y-14,54,y+4); c.close_path(); col(c,h); c.fill(); circ(c,108+sw,y+18,14,'ffffff'); rr(c,-66,y-8,132,22,11); col(c,'ffffff'); c.fill()
def big(c,k,x,y,s,t,op=1,hl=None,over=None,shut=False,wk=0,cap=None,look=0,rot=0,arms=None,body=True):
    """close-up friend: head at x,y; over(c) draws in head units on top of the mouth"""
    hd,F,D,S=HEAD[k]; c.save(); c.translate(x,y); c.scale(s,s)
    if body:
        box(c,-74,56,148,200,56,F if k!='panda' else 'ffffff'); c.save(); rr(c,-74,56,148,200,56); c.clip(); col(c,S); c.rectangle(-80,70,160,200); c.fill(); c.restore()
    if arms:
        for q,p in zip((-1,1),arms):
            if p: limb(c,q*62,96,*p,30,F); circ(c,*p,18,F)
    c.save(); c.rotate(rot+look*.08); SHUT[0]=shut; hd(c,t,0); SHUT[0]=False; (happy(c,k) if shut else 0)
    if wk: wink(c,k,wk)
    if op>0: grin(c,k,t,op,hl)
    if cap: nightcap(c,k,cap,t)
    if over: over(c)
    c.restore(); c.restore()
def tooth(c,x,y,s,t,k=0,o=0,ph=0,br=None,up=0):
    """tooth friend with arms and legs; y = ground"""
    if s<.03: return
    a=math.sin(ph); c.save(); c.translate(x,y-up); c.scale(s,s)
    for q in (-1,1): lf=max(0,q*a)*20; limb(c,q*28,-40,q*32,-8-lf,12,'9fc3e6'); ell(c,q*38,-6-lf,21,11,('ff7fae','2fb5ae','ff9a3c','8a6ae0','ffc93c')[k%5])
    c.rotate(.07*a); c.translate(0,-120)
    for q in (-1,1):
        p=(q*98,-46-26*q*a) if br is None or q<0 else (96,-40+10*a)
        limb(c,q*62,0,*p,14,'dcebf8'); circ(c,*p,14,'ffffff')
    c.move_to(-76,-40); c.curve_to(-80,-96,-30,-104,0,-84); c.curve_to(30,-104,80,-96,76,-40); c.curve_to(76,20,66,84,38,88); c.curve_to(18,90,20,48,0,48); c.curve_to(-20,48,-18,90,-38,88); c.curve_to(-66,84,-76,20,-76,-40); c.close_path(); col(c,'ffffff'); c.fill_preserve(); c.set_line_width(5); col(c,'cfe2f3'); c.stroke()
    ell(c,-46,-62,12,18,'e6f3fd',.5); face(c,t,k*1.3+1,26,-26,9.5,o,'ffa9b8'); mouth(c,2,o,16)
    if br: brush(c,96,-90+10*a,.42,*br,-pi/2,1,0,300)
    c.restore()
def window(c,x,y,w,h,n,t,fn=None):
    box(c,x-18,y-18,w+36,h+36,34,'ffffff'); c.save(); rr(c,x,y,w,h,20); c.clip()
    g=C.LinearGradient(0,y,0,y+h); 
    for p,a,b in ((0,'62bdf5','1f2b6b'),(1,'dff3ff','5a5fb0')): g.add_color_stop_rgb(p,*mix(a,b,n))
    c.set_source(g); c.paint()
    if n>.4: [circ(c,x+w*((j*53)%97)/97,y+h*((j*31)%61)/75,3.2+1.3*math.sin(t*1.6+j),'fff6c9') for j in range(16)]
    (fn and fn()); c.restore()
def tiles(c,a,b,sz=150,ox=0):
    c.set_source_rgb(*hx(a)); c.paint(); c.set_line_width(7); col(c,b)
    for j in range(15): c.move_to(j*sz+ox%sz-sz,0); c.line_to(j*sz+ox%sz-sz,1080)
    for j in range(9): c.move_to(0,j*sz+30); c.line_to(1920,j*sz+30)
    c.stroke()
def counter(c,y=850,h='ffffff',front='f3b57a'):
    box(c,-40,y,2000,60,22,h); c.rectangle(-40,y+46,2000,400); col(c,front); c.fill(); c.rectangle(-40,y+46,2000,12); col(c,mh(front,'6a3a1a',.25)); c.fill()
def cup(c,x,y,s,h='8fd0f5'): box(c,x-52*s,y-120*s,104*s,120*s,18*s,h); box(c,x-60*s,y-126*s,120*s,20*s,10*s,'ffffff'); heart(c,x,y-58*s,18*s,'ffffff')
def bubwipe(c,t,tt,fn,d=.8):
    k=(t-tt+d/2)/d
    if k<=0: return
    if k>=1: fn(); return
    r=1130*k**1.5+3; c.save(); c.new_sub_path(); c.arc(960,560,r,0,2*pi); c.clip(); fn(); c.restore(); c.new_sub_path(); c.arc(960,560,r,0,2*pi); c.set_line_width(16); col(c,'ffffff',.95); c.stroke(); c.new_sub_path(); c.arc(960,560,r*.86,1.08*pi,1.36*pi); c.set_line_width(12); c.stroke()
def bubbles(c,t,n=10,a=.6,seed=0,y0=900,y1=0):
    for k in range(n):
        r=random.Random(k*7+seed); u=(r.random()+t*(.05+.03*r.random()))%1; x=1920*r.random()+30*math.sin(t+k); y=y0+(y1-y0)*u; R=16+26*r.random(); f=min(1,8*u,8*(1-u))*a
        c.new_sub_path(); c.arc(x,y,R,0,2*pi); col(c,'ffffff',.28*f); c.fill_preserve(); c.set_line_width(4); col(c,'ffffff',f); c.stroke(); ell(c,x-R*.35,y-R*.35,R*.2,R*.13,'ffffff')
