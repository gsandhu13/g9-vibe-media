# Rainy-day kit: friends in raincoats and boots, wet puppy, snail, worm, dancing raindrops, puddles, splashes, drop-shaped scene wipes.
from abckit import *
COAT={'cat':('3f7fe0','2f62b8','e8413c','bcd6ff'),'bear':('45b36b','2f8f52','ffb52e','c8f0d2'),'duck':('ffcb3a','e8a91c','8a5ad6','fff1b8')}   # coat, dark, boots, dots
def kid(c,x,y,s,t,k,o=0,la='d',ra='d',feet=(0,0),rot=0,look=0,sq=0,coat=1,boots=1,zipk=1,mud=0,shut=False,bk=(1,1)):
    """friend in rain clothes; y = ground. coat/boots 0..1 = put on. la/ra: d,u,w or a point (chest 0,100)"""
    hd,F,D,_=HEAD[k]; A,B,R,P=COAT[k]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*(1+.05*sq),s*(1-.06*sq)); c.translate(0,-180)
    for i,q in enumerate((-1,1)):
        yy=-feet[i]; limb(c,q*32,130,q*(34+feet[i]*.12),158+yy,34,F if k!='duck' else 'ffb04a')
        c.save(); c.translate(q*(34+feet[i]*.12),yy)
        b=min(1,boots*bk[i])
        if b<=0: ell(c,q*4,168,30,15,D)
        else: box(c,-25,120,50,58,14,R); box(c,-29+(q<0)*-8,152,66,28,13,R); box(c,-28,116,56,14,7,mh(R,'ffffff',.35)); limb(c,-30+(q<0)*-6,178,32+(q>0)*2-(q<0)*2,178,6,mh(R,'000000',.25)); circ(c,-10,136,4,mh(R,'ffffff',.5))
        c.restore()
    if k=='duck': ell(c,0,104,62,58,F)
    else: box(c,-60,40,120,122,54,F); ell(c,0,104,36,40,mh(F,'ffffff',.5))
    if coat>.02:
        c.save(); c.translate(0,-0*(1-coat))
        def body(): c.move_to(-50,46); c.curve_to(-66,80,-80,120,-86,150); c.curve_to(-50,162,50,162,86,150); c.curve_to(80,120,66,80,50,46); c.close_path()
        body(); col(c,A); c.fill(); c.save(); body(); c.clip(); limb(c,-92,150,92,150,16,B)
        for a,b in ((-52,92),(-30,126),(52,92),(30,126),(-62,134),(62,134),(-28,72),(28,72)): circ(c,a,b,7,P)
        yz=150-96*zipk
        if zipk<1: c.move_to(0,yz); c.line_to(-26,40); c.line_to(26,40); c.close_path(); col(c,'fff6e8'); c.fill()
        c.restore(); limb(c,0,154,0,yz,7,'ffffff')
        for j in range(int((150-yz)//12)): limb(c,-5,150-j*12,5,150-j*12,3,'9fb0cc')
        box(c,-7,yz-6,14,22,6,'ffd84a'); c.restore()
        ell(c,0,50,60,18,B)
    AC=A if coat>.02 else (F if k!='duck' else 'dfe8f5'); H=F if k!='duck' else 'dfe8f5'
    for q,a in ((-1,la),(1,ra)):
        p={'d':(q*84,132),'u':(q*100,16),'w':(q*(102+16*math.sin(t*7)),10)}[a] if isinstance(a,str) else a
        circ(c,*p,19,H); mx,my=q*52+(p[0]-q*52)*.84,78+(p[1]-78)*.84; limb(c,q*52,78,mx,my,34,AC)
        circ(c,*p,18,H)
    if mud>.02:
        for a,b,r in ((-40,108,13),(34,84,11),(20,134,15),(-58,140,10),(56,120,9)): circ(c,a,b,r*mud,'9a6a45')
    c.translate(look*9,0); c.rotate(look*.1); SHUT[0]=False; hd(c,t,min(o,1.4))
    if mud>.02: [circ(c,a,b,r*mud,'9a6a45') for a,b,r in ((-46,34,9),(50,-40,8))]
    if coat>.5 and k=='duck': c.save(); c.arc(0,-26,72,pi,2*pi); c.close_path(); col(c,A); c.fill(); box(c,-96,-40,192,20,10,B); c.restore()
    c.restore()
def puppy(c,x,y,s,t,o=0,shake=0,sit=True,rot=0,mud=0,wag=1,feet=(0,0)):
    F,E,B='f6dfb8','a8683c','fff4df'; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); 
    a=.5+.35*math.sin(t*9)*wag; taper(c,(60,-50),(120,-60),(120+30*math.sin(a),-130),16,9,F)
    ell(c,0,-78,74,80,F); ell(c,0,-62,46,56,B)
    for i,q in enumerate((-1,1)): ell(c,q*62,-16,30,18,E); limb(c,q*28,-70,q*30,-18-feet[i],30,F); ell(c,q*31,-12-feet[i],24,14,B)
    box(c,-44,-146,88,18,9,'37a6b8'); circ(c,0,-122,12,'ffd42e')
    w=math.sin(t*22)*shake; c.translate(0,-206); c.rotate(.22*w)
    ell(c,0,0,84,74,F); ell(c,34,-18,34,36,E,.2)
    for q in (-1,1): c.save(); c.translate(q*66,-44); c.rotate(q*(-.15-.75*abs(w))+.1*math.sin(t*3)); c.scale(1,1); ell(c,q*10,48,25,58,E); c.restore()
    if shake>.3: [ (c.move_to(q*28-11,-10+4),c.line_to(q*28,-14),c.line_to(q*28+11,-10+4),c.set_line_width(5),c.set_line_cap(C.LINE_CAP_ROUND),col(c,'2b2140'),c.stroke()) for q in (-1,1)]
    else: face(c,t,8,30,-12,10,o,'ff9aa2')
    ell(c,0,26,38,28,B); ell(c,0,10,15,11,'2b2140'); mouth(c,30,o,15)
    if mud: [circ(c,a,b,r*mud,'9a6a45') for a,b,r in ((-46,34,10),(-8,-52,9),(20,150,13),(-34,120,11))]
    c.restore()
def snail(c,x,y,s,t,o=0,hat=True):
    c.save(); c.translate(x,y); c.scale(s,s); st=6*math.sin(t*2.4)
    c.move_to(-150-st,0); c.curve_to(-120,-34,-60,-44,0,-44); c.curve_to(60,-44,70,-60,78,-110); c.curve_to(84,-170,176,-168,176,-100); c.curve_to(176,-40,170,0,120+st,0); c.close_path(); col(c,'ffd79a'); c.fill()
    circ(c,-30,-104,88,'c86fd0'); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND); 
    for j in range(60):
        a=j*.21; r=72-j*1.18; (c.move_to if j==0 else c.line_to)(-30+r*math.cos(a+.6),-104+r*math.sin(a+.6))
    col(c,'f3b6ee'); c.stroke()
    for q in (-1,1): e=q*22+3*math.sin(t*2+q); limb(c,126+q*14,-144,126+e,-196,10,'ffd79a'); circ(c,126+e,-202,17,'ffffff'); circ(c,128+e,-201,9.5,'2b2140'); circ(c,131+e,-205,3.5,'ffffff'); ell(c,126+q*30,-104,10,7,'ff9aa2')
    c.translate(126,-108); mouth(c,6,o,14); c.restore()
def worm(c,x,y,s,t,o=0,up=1):
    """pops out of a soil mound; up 0..1"""
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,4,130,34,'8a5a3c'); ell(c,0,-2,74,17,'5f3b26'); c.save(); c.rectangle(-400,-600,800,600); c.clip()
    h=270*up; sw=18*math.sin(t*2.6)
    pts=[(sw*math.sin(u*2.4+t*2)*u,20-h*u) for u in [j/26 for j in range(27)]]
    for px,py in pts: circ(c,px,py,42,'ff9fb0')
    for j in range(4,20,4): px,py=pts[j]; c.move_to(px-36,py-6); c.curve_to(px-16,py+8,px+16,py+8,px+36,py-6); c.set_line_width(6); col(c,'f07f96'); c.stroke()
    c.translate(pts[-1][0],pts[-1][1]); circ(c,0,0,52,'ff9fb0'); face(c,t,9,20,-8,8.5,o,'ff6f8a'); mouth(c,14,o,14)
    ell(c,0,-40,58,13,'2fa8a0'); c.arc(0,-42,38,pi,2*pi); c.close_path(); col(c,'41c4ba'); c.fill(); circ(c,0,-82,8,'ffd42e'); c.restore()
    for q in range(5): ell(c,-104+q*52,14+4*(q%2),34,16,'9c6a48')
    c.restore()
def droppath(c,x,y,r): c.move_to(x,y-r*1.75); c.curve_to(x+r*.35,y-r*1.05,x+r,y-r*.55,x+r,y+r*.05); c.curve_to(x+r,y+r*.62,x+r*.55,y+r,x,y+r); c.curve_to(x-r*.55,y+r,x-r,y+r*.62,x-r,y+r*.05); c.curve_to(x-r,y-r*.55,x-r*.35,y-r*1.05,x,y-r*1.75); c.close_path()
def drop(c,x,y,r,h='6cc3f5',a=1):
    if r<1: return
    droppath(c,x,y,r); col(c,h,a); c.fill(); ell(c,x-r*.4,y,r*.17,r*.3,'e4f6ff',.3)
DH=['6cc3f5','4fa9ec','8ad8f2','7fb4ff']
def dropman(c,x,y,s,t,k=0,o=0,ph=0,up=0,tilt=0):
    """dancing raindrop, y = feet"""
    if s<.03: return
    h=DH[k%4]; d=mh(h,'2460b0',.35); c.save(); c.translate(x,y); c.scale(s,s); a=math.sin(ph)
    for q in (-1,1): lf=max(0,q*a)*24; limb(c,q*18,-34,q*(24+lf*.4),-6-lf,9,d); ell(c,q*(30+lf*.4),-5-lf,15,8,'ff8a5c')
    c.translate(0,-88-up); c.rotate(tilt+.12*a)
    for q in (-1,1): limb(c,q*50,8,q*88,-20-34*q*a,10,d); circ(c,q*88,-20-34*q*a,10,d)
    drop(c,0,0,60,h); face(c,t,k*1.3,20,-4,8,o,'ff9ab0'); mouth(c,20,o,13); c.restore()
def puddle(c,x,y,rx,ry,t,h='7cc4ef',edge='a98b63'):
    n=40
    def sh(k):
        for j in range(n): a=j*2*pi/n; w=1+.05*math.sin(a*3+1)+.03*math.sin(a*5+2); (c.move_to if j==0 else c.line_to)(x+rx*k*w*math.cos(a),y+ry*k*w*math.sin(a))
        c.close_path()
    sh(1.06); col(c,edge); c.fill(); sh(1); col(c,h); c.fill(); c.save(); sh(1); c.clip(); ell(c,x-rx*.2,y-ry*.35,rx*.8,ry*.42,mh(h,'ffffff',.35))
    for j in range(5):
        u=(t*.55+j*.37)%1; r=random.Random(j+int(t*.55+j*.37)*7); xx=x+rx*(r.random()*1.5-.75); yy=y+ry*(r.random()*1.1-.55); c.save(); c.translate(xx,yy); c.scale(1,.3); c.new_sub_path(); c.arc(0,0,12+70*u,0,2*pi); c.restore(); c.set_line_width(5); col(c,'ffffff',.8*(1-u)); c.stroke()
    c.restore()
def splash(c,x,y,t,t0,s=1,h='8fd3f7',seed=0,n=14):
    u=t-t0
    if not 0<=u<.95: return
    f=ez((.95-u)/.35)
    c.save(); c.translate(x,y); c.scale(1,.28); c.new_sub_path(); c.arc(0,0,(60+330*u)*s,0,2*pi); c.restore(); c.set_line_width(9*(1-u)+1); col(c,'ffffff',.85*(1-u)); c.stroke()
    r=random.Random(seed*31+n)
    for j in range(n):
        q=(j+.5)/n*2-1; vx=q*(260+120*r.random()); vy=(620+260*r.random())*(1-.35*abs(q)); yy=-vy*u+950*u*u
        if yy<40: drop(c,x+vx*u*s,y+yy*s,(13+9*r.random())*s*f,(h,'ffffff','6cc3f5')[j%3])
def rain(c,t,n=60,a=.75,h='e2f2ff',sp=.5,bot=930):
    if a<=0: return
    c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(6); col(c,h,a)
    for k in range(n): r=random.Random(k*17+3); x=1960*r.random()-20; y=-60+(bot+60)*((r.random()+t*sp*(.85+.3*r.random()))%1); c.move_to(x,y); c.line_to(x-4,y+24)
    c.stroke()
def pcloud(c,x,y,s,h='ffffff',t=0,seed=None,o=0,a=1):
    c.save(); c.translate(x,y); c.scale(s,s); d=mh(h,'8fa6cc',.3)
    P=((-150,20,70),(-80,-40,88),(20,-66,104),(110,-30,84),(170,24,62))
    if a<1: c.push_group()
    for u,(dx,dy,r) in enumerate(P): circ(c,dx,dy+10,r,d)
    box(c,-216,10,444,90,44,d)
    for dx,dy,r in P: circ(c,dx,dy,r,h)
    box(c,-216,0,444,84,42,h)
    if seed is not None: c.save(); c.translate(6,4); c.scale(1.5,1.5); face(c,t,seed,30,-8,9,o,'ffb3c0'); mouth(c,18,o,14); c.restore()
    if a<1: c.pop_group_to_source(); c.paint_with_alpha(a)
    c.restore()
def sky(c,a,b,y=760):
    g=C.LinearGradient(0,0,0,y); g.add_color_stop_rgb(0,*hx(a)); g.add_color_stop_rgb(1,*hx(b)); c.set_source(g); c.paint()
def hill(c,y,amp,w,ph,h):
    c.move_to(-40,1200)
    for x in range(-40,1981,30): c.line_to(x,y+amp*math.sin(x/w+ph))
    c.line_to(1980,1200); c.close_path(); col(c,h); c.fill()
def tuft(c,x,y,h='4fa048',s=1): [limb(c,x+q*9*s,y,x+q*16*s,y-24*s,5*s,h) for q in (-1,0,1)]
def jump(t,words,H,d=.44):
    for s in words:
        if s<=t<s+d: return H*math.sin(pi*(t-s)/d)
    return 0
def stomp(t,w,H=46): return H*math.sin(pi*cl((t-w+.34)/.34)) if w-.34<t<w else 0
def wipe(c,t,tt,fn,d=.8):
    """drop-shaped opening onto the next scene"""
    k=(t-tt+d/2)/d
    if k<=0: return
    if k>=1: fn(); return
    r=1500*k**1.7+4; c.save(); droppath(c,960,560+r*.25,r); c.clip(); fn(); c.restore(); droppath(c,960,560+r*.25,r); c.set_line_width(16); col(c,'ffffff',.95); c.stroke()
