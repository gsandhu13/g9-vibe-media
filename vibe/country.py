"""Reusable parts for farm / barn-dance country stories on top of winter.py: old pickup (side `truck`, front `truckfront`), light beams, hayfield, round bales,
treeline, gate, county hall, hound, fireflies, firefly chandelier, seen-from-above dancers, wedding lights. People = actors.fig with the palettes below (cowboy hat = 'cow', boots = 'boot')."""
from winter import *
import actors
HE=dict(top='7aa0c4',top2='4d7296',leg='34456e',leg2='263252',hair='3a2418',skin='c58a66',boot='6b4028',cow='d9b57c',cow2='8a6236')
SHE=dict(top='46c58a',top2='2b9a68',leg='d39a78',leg2='b87f60',hair='8a4526',skin='d8a07e',boot='c0503c')
HE2=dict(HE,hair='54443a'); SHE2=dict(SHE,hair='9a5a3a')
HE3=dict(HE,hair='e6e6ee',skin='c08a6a'); SHE3=dict(SHE,hair='e2e2ee',top='3fae7e',top2='278660')
BARE=lambda p:{k:v for k,v in p.items() if k!='boot'}
GROOM=dict(top='2c3c66',top2='1c2848',leg='2c3c66',leg2='1c2848',hair='2a1a16',skin='b87f5c',boot='1a1420'); BRIDE=dict(top='fffaf2',top2='dcd0dc',leg='d8a07e',leg2='b87f60',hair='8a4526',skin='dda684',boot='fff0e8')
def shadowe(c,w,a=.5,h='04101c',sk=0): c.save(); c.translate(sk,0); c.scale(1,.12); rad(c,0,0,w,h,a); c.restore()
# ---------- pickup, units as fig (person = 100), wheels on y=0, looking right, about 270 long ----------
def wheel(c,x,ph,r=20):
    c.arc(x,-r,r,0,7); col(c,'14121c'); c.fill(); c.arc(x,-r,r*.80,0,7); col(c,'2a2632'); c.fill(); c.arc(x,-r,r*.56,0,7); col(c,'d8cdb8'); c.fill(); c.arc(x,-r,r*.40,0,7); col(c,'8d3426'); c.fill(); c.arc(x,-r,r*.22,0,7); col(c,'e6dcc8'); c.fill()
    for k in range(5): a=ph+k*1.2566; c.arc(x+math.cos(a)*r*.48,-r+math.sin(a)*r*.48,r*.05,0,7); col(c,'5a5260'); c.fill()
def truck(c,ph=0,red='b8402f',dk='6e2229',hi='f08a62',lamp='fff3c4',people=None,glass='21405a',hay=False):
    G=lambda y0,y1:lin(c,0,y0,0,y1,[(0,hi,1),(.22,red,1),(1,dk,1)])
    c.rectangle(-118,-34,230,12); col(c,'1a1420'); c.fill()
    if hay:
        for a,b in ((-112,-64),(-76,-66),(-95,-84)): rrect(c,a-2,b-20,40,22,5); col(c,'e2b04e'); c.fill(); [(c.move_to(a+2+k*7,b-18),c.line_to(a+4+k*7,b),c.set_line_width(1),col(c,'a87428'),c.stroke()) for k in range(6)]
    rrect(c,-134,-66,104,36,4); G(-68,-28); c.fill(); rrect(c,-137,-69,110,6,3); col(c,hi); c.fill()
    for y in (-56,-46): c.move_to(-128,y); c.line_to(-36,y); c.set_line_width(1.2); col(c,dk,.7); c.stroke()
    # cab
    c.move_to(-28,-30); c.line_to(-28,-84); c.curve_to(-27,-100,-18,-105,-4,-105); c.curve_to(16,-105,28,-102,36,-88); c.line_to(46,-68); c.line_to(48,-26); c.line_to(-28,-26); c.close_path(); G(-106,-26); c.fill()
    c.move_to(-20,-70); c.line_to(-20,-84); c.curve_to(-19,-94,-12,-97,-2,-97); c.line_to(6,-97); c.line_to(6,-70); c.close_path(); col(c,glass); c.fill(); c.move_to(10,-70); c.line_to(10,-97); c.curve_to(22,-97,26,-92,31,-84); c.line_to(38,-70); c.close_path(); col(c,glass); c.fill()
    if people:
        c.save(); c.rectangle(-20,-97,58,27); c.clip()
        for x,p in people: c.arc(x,-80,6.4,0,7); col(c,p['skin']); c.fill(); c.arc(x-1.5,-82,6.4,2.2,6.0); col(c,p['hair']); c.fill(); smooth(c,[(x-9,-68),(x-7,-74),(x+5,-74),(x+8,-68)]); col(c,p['top']); c.fill(); (c.save(),c.translate(x,-81),cowhat(c,p,1),c.restore()) if p.get('cow') else None
        c.restore()
    c.move_to(-14,-74); c.line_to(-4,-95); c.move_to(18,-74); c.line_to(25,-92); c.set_line_width(2); col(c,'ffffff',.22); c.stroke()
    c.move_to(8,-68); c.line_to(8,-30); c.move_to(-24,-66); c.line_to(-24,-30); c.set_line_width(1.1); col(c,dk,.8); c.stroke(); rrect(c,-18,-60,11,2.6,1.2); col(c,'f0e6d6'); c.fill()
    # hood and nose
    c.move_to(42,-71); c.curve_to(70,-76,104,-73,120,-62); c.curve_to(127,-56,129,-44,128,-30); c.line_to(46,-28); c.close_path(); G(-76,-28); c.fill()
    c.move_to(48,-62); c.curve_to(72,-66,96,-65,112,-58); c.set_line_width(1.4); col(c,'f4d8b0',.8); c.stroke(); [(c.move_to(62+k*7,-56),c.line_to(66+k*7,-47),c.set_line_width(1.6),col(c,dk,.8),c.stroke()) for k in range(4)]
    # fenders
    for x,a,b in ((-82,-30,28),(84,-36,42)):
        c.move_to(x+a,-24); c.curve_to(x+a+2,-46,x-14,-53,x+4,-52); c.curve_to(x+24,-51,x+b-3,-40,x+b,-24); c.close_path(); G(-54,-20); c.fill(); c.move_to(x+a+5,-30); c.curve_to(x+a+8,-46,x-10,-49.5,x+4,-49); c.set_line_width(1.5); col(c,'ffd8b0',.55); c.stroke()
        c.arc(x,-20,23.5,math.pi,0); c.close_path(); col(c,'120e18'); c.fill()
    rrect(c,-48,-26,96,6,2); col(c,dk); c.fill(); rrect(c,122,-32,12,7,3); col(c,'e6e0da'); c.fill(); rrect(c,-140,-32,8,7,3); c.fill()
    c.save(); c.translate(121,-52); c.scale(.62,1); c.arc(0,0,8.4,0,7); c.restore(); col(c,'e6e0da'); c.fill(); c.save(); c.translate(123,-52); c.scale(.5,1); c.arc(0,0,6.6,0,7); c.restore(); col(c,lamp); c.fill(); rrect(c,-138,-52,4,7,1.5); col(c,'ff5a40'); c.fill()
    wheel(c,-82,ph); wheel(c,84,ph)
LAMP=(125,-52)
def truckfront(c,red='b8402f',dk='6e2229',hi='f08a62',lamps=(1,1),glass='1c3850',driver=0):
    """front view, about 112 wide, lamps at x=+-39, y=-51"""
    for s in (-1,1): rrect(c,s*41-11,-30,22,30,6); col(c,'14121c'); c.fill()
    c.move_to(-34,-62); c.line_to(-30,-92); c.curve_to(-26,-106,26,-106,30,-92); c.line_to(34,-62); c.close_path(); lin(c,0,-106,0,-60,[(0,hi,1),(.3,red,1),(1,dk,1)]); c.fill()
    c.move_to(-28,-66); c.line_to(-25,-90); c.curve_to(-20,-98,20,-98,25,-90); c.line_to(28,-66); c.close_path(); col(c,glass); c.fill(); c.rectangle(-.8,-97,1.6,32); col(c,dk); c.fill(); poly(c,[(-22,-68),(-12,-94),(-7,-95),(-15,-68)],'ffffff',.13)
    if driver:   # someone at the wheel, lit by the radio
        c.save(); c.move_to(-28,-66); c.line_to(-25,-90); c.curve_to(-20,-98,20,-98,25,-90); c.line_to(28,-66); c.close_path(); c.clip(); rad(c,4,-72,30,'ffb050',.85*driver); smooth(c,[(-24,-62),(-22,-74),(-15,-78),(-9,-78),(-3,-74),(-1,-62)]); col(c,mix('0c1a24','7aa0c4',.45*driver)); c.fill(); c.arc(-12,-82,4.6,0,7); col(c,mix('0c1a24','c58a66',.6*driver)); c.fill(); c.translate(-12,-83.5); c.scale(.66,.66); cowhat(c,dict(cow=mix('14222c','d9b57c',.6*driver),cow2=mix('0c161e','8a6236',.5*driver)),0); c.restore()
    for s in (-1,1): c.move_to(s*34,-78); c.line_to(s*48,-80); c.set_line_width(1.6); col(c,'d8d0c8'); c.stroke(); rrect(c,s*50-5,-86,10,11,3); col(c,'d8d0c8'); c.fill()
    for s in (-1,1):
        c.move_to(s*20,-22); c.line_to(s*22,-52); c.curve_to(s*26,-66,s*48,-66,s*54,-48); c.curve_to(s*57,-38,s*57,-26,s*56,-20); c.close_path(); lin(c,0,-66,0,-20,[(0,hi,1),(.35,red,1),(1,dk,1)]); c.fill()
    c.move_to(-25,-20); c.curve_to(-31,-50,-28,-70,-18,-76); c.curve_to(-8,-80,8,-80,18,-76); c.curve_to(28,-70,31,-50,25,-20); c.close_path(); lin(c,0,-80,0,-20,[(0,hi,1),(.25,red,1),(1,dk,1)]); c.fill(); c.move_to(0,-78); c.line_to(0,-62); c.set_line_width(2); col(c,'f0e6d6'); c.stroke()
    rrect(c,-19,-58,38,32,8); col(c,'17131f'); c.fill(); [(rrect(c,-18,-56+k*6,36,2.6,1.2),col(c,'e8e0d4'),c.fill()) for k in range(5)]
    for s,o in zip((-1,1),lamps): c.arc(s*39,-51,9.6,0,7); col(c,'e8e0d4'); c.fill(); c.arc(s*39,-51,7.8,0,7); col(c,mix('4a4a58','fff6d0',o)); c.fill()
    rrect(c,-60,-26,120,8,4); lin(c,0,-26,0,-18,[(0,'fffaf0',1),(1,'8a8494',1)]); c.fill()
_G=np.mgrid[0:H//8,0:W//8].astype(np.float32)*8+4
def beam(fr,x,y,ang,L_,w0,w1,h,a,fall=1.5):
    """volumetric headlight beam, ang in radians (0 = right)"""
    if a<=.01: return
    yy,xx=_G; dx,dy=xx-x,yy-y; ca,sa=math.cos(ang),math.sin(ang); u=(dx*ca+dy*sa)/L_; v=dy*ca-dx*sa; wd=np.maximum(2,w0+(w1-w0)*np.clip(u,0,1.2)); I=np.exp(-(v/wd)**2*1.8)*np.clip(1-u,0,1)**fall*np.clip(u*L_/30+.4,0,1)*255*a
    I=cv2.resize(I.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); b=bgr(h); cv2.add(fr,np.clip(cv2.merge([I*b[0]/255,I*b[1]/255,I*b[2]/255]),0,255).astype(np.uint8),fr)
def pool(fr,x,y,rx,ry,h,a):
    if a<=.01: return
    yy,xx=_G; I=np.clip(1-np.hypot((xx-x)/rx,(yy-y)/ry),0,1)**1.4*255*a; I=cv2.resize(I.astype(np.float32),(W,H),interpolation=cv2.INTER_LINEAR); b=bgr(h); cv2.add(fr,np.clip(cv2.merge([I*b[0]/255,I*b[1]/255,I*b[2]/255]),0,255).astype(np.uint8),fr)
def lampflare(fr,x,y,r,a,t=0,h='ffd890'):
    glow(fr,x,y,int(r*5.2),h,.50*a); glow(fr,x,y,int(r*2.4),'fff2c8',.8*a); glow(fr,x,y,int(r*1.1),'ffffff',a)
    o=np.zeros((H//4,W//4,3),np.uint8)
    for k in range(6): q=k*math.pi/3+.26+.03*math.sin(t*.8); l=r*(3.2+1.2*(k%2)); cv2.line(o,(int((x-math.cos(q)*l)*4),int((y-math.sin(q)*l)*4)),(int((x+math.cos(q)*l)*4),int((y+math.sin(q)*l)*4)),bgr(h),1,cv2.LINE_AA,4)
    cv2.add(fr,cv2.convertScaleAbs(cv2.resize(cv2.GaussianBlur(o,(0,0),1.2),(W,H)),alpha=.5*a),fr)
# ---------- land ----------
def hay(c,hy,top,bot,hi,seed=1,vx=None,n=1500,rows=22,a=.16):
    """cut hayfield in perspective: swaths run to a vanishing point, stubble gets longer towards us"""
    vx=W/2 if vx is None else vx; r=np.random.default_rng(seed); c.rectangle(-PX,hy,LW,H+PY-hy); lin(c,0,hy,0,H+PY,[(0,top,1),(1,bot,1)]); c.fill(); B=H+PY; st=LW*3.2/rows
    for k in range(rows): x=vx-LW*1.6+k*st; poly(c,[(vx+(x-vx)*.03,hy),(vx+(x+st*.5-vx)*.03,hy),(x+st*.5,B),(x,B)],hi,a)
    for _ in range(n):
        q=r.random()**1.5; y=hy+3+q*(B-hy); x=r.uniform(-PX,W+PX); l=S*(.004+.022*q); c.move_to(x,y); c.line_to(x+r.uniform(-.5,.5)*l,y-l); c.set_line_width(1+2.2*q); col(c,(hi,top,bot)[r.integers(3)],.55); c.stroke()
def treeline(c,y,h,cc,seed=1,rim=None,x0=None,x1=None):
    r=np.random.default_rng(seed); x=-PX if x0 is None else x0; x1=W+PX if x1 is None else x1; P=[]
    while x<x1: q=h*r.uniform(.45,1); P.append((x,q)); x+=q*r.uniform(.45,.8)
    for x,q in P:
        for _ in range(9): c.arc(x+r.normal(0,q*.26),y-q*r.uniform(.2,.85),q*r.uniform(.16,.30),0,7); col(c,cc); c.fill()
        if rim: [(c.arc(x+r.normal(0,q*.22),y-q*r.uniform(.7,1.0),q*.07,0,7),col(c,rim,.35),c.fill()) for _ in range(4)]
    if x0 is None and x1>W: c.rectangle(-PX,y-h*.3,LW,h*.34); col(c,cc); c.fill()
def bale(c,x,y,r,h='d9a648',dk='7a5226',hi='ffdf8c',seed=0):
    """round bale, 3/4 view, y = ground"""
    c.save(); c.translate(x,y-r*.98); rrect(c,-r*.1,-r*1.0,r*1.55,r*2.0,r*.75); lin(c,0,-r,0,r,[(0,hi,1),(.35,h,1),(1,dk,1)]); c.fill(); rn=np.random.default_rng(seed)
    for k in range(12): a=-r*.92+k*r*.165; c.move_to(r*.1,a); c.line_to(r*(1.42-.35*abs(a/r)**3),a+r*.03); c.set_line_width(r*.02); col(c,dk,.35); c.stroke()
    c.save(); c.scale(.86,1); c.arc(0,0,r,0,7); c.restore(); g=C.RadialGradient(-r*.2,-r*.3,0,0,0,r*1.05); [g.add_color_stop_rgba(p,*hx(q),1) for p,q in ((0,hi),(.5,h),(1,mix(h,dk,.65)))]; c.set_source(g); c.fill()
    c.save(); c.scale(.86,1); c.move_to(0,0)
    for k in range(1,90): q=k/90; an=q*22; c.line_to(math.cos(an)*r*.92*q,math.sin(an)*r*.92*q)
    c.restore(); c.set_line_width(r*.03); col(c,dk,.5); c.stroke()
    for _ in range(14): a=rn.uniform(0,6.28); c.move_to(math.cos(a)*r*.84,math.sin(a)*r*.98); c.line_to(math.cos(a+.1)*r*.95,math.sin(a+.1)*r*1.1); c.set_line_width(r*.02); col(c,h); c.stroke()
    c.restore()
def fence(c,x0,x1,y,h,cc,step=None,hi=None):
    step=step or h*1.5; n=int((x1-x0)/step)
    for a in (.36,.72): c.rectangle(x0,y-h*a-h*.05,x1-x0,h*.09); col(c,cc); c.fill(); (c.rectangle(x0,y-h*a-h*.05,x1-x0,h*.02),col(c,hi,.6),c.fill()) if hi else None
    for k in range(n+1): x=x0+k*step; rrect(c,x-h*.06,y-h,h*.12,h*1.05,h*.03); col(c,cc); c.fill()
def words(c,s,x,y,sz,h,a=1):
    c.select_font_face('Georgia',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(sz); e=c.text_extents(s); c.move_to(x-e[2]/2-e[0],y); col(c,h,a); c.show_text(s); c.new_path()
def hallfront(c,x,y,s,wall='c9bfa8',wall2='7f7f8a',roof='2a3444',trim='f0e6d0',win=None,sign='COUNTY HALL'):
    """clapboard county hall from the front; y = ground, s = width. win=None dark windows, else colour. door = +-.085s, .30s high"""
    P=lambda *p:[(x+a*s,y+b*s) for a,b in p]; poly(c,P((-.5,0),(-.5,-.42),(0,-.70),(.5,-.42),(.5,0)),wall); c.save(); c.move_to(*P((-.5,0))[0]); [c.line_to(*q) for q in P((-.5,-.42),(0,-.70),(.5,-.42),(.5,0))]; c.close_path(); c.clip()
    for k in range(30): c.rectangle(x-s*.5,y-k*s*.0235,s,s*.004); col(c,wall2,.55); c.fill()
    lin(c,0,y-s*.7,0,y,[(0,wall2,.0),(1,wall2,.55)]); c.paint(); c.restore(); c.new_path()
    c.move_to(*P((-.56,-.39))[0]); c.line_to(*P((0,-.715))[0]); c.line_to(*P((.56,-.39))[0]); c.set_line_width(s*.045); col(c,roof); c.stroke()
    w=win or '1a2a3e'
    for a in (-.36,-.22,.22,.36): rrect(c,x+a*s-s*.045,y-s*.33,s*.09,s*.17,s*.01); col(c,trim); c.fill(); c.rectangle(x+a*s-s*.036,y-s*.322,s*.072,s*.154); col(c,w); c.fill(); c.rectangle(x+a*s-s*.003,y-s*.322,s*.006,s*.154); c.rectangle(x+a*s-s*.036,y-s*.25,s*.072,s*.006); col(c,trim); c.fill()
    c.rectangle(x-s*.105,y-s*.32,s*.21,s*.32); col(c,trim); c.fill(); c.rectangle(x-s*.088,y-s*.30,s*.176,s*.30); col(c,w); c.fill(); rrect(c,x-s*.20,y-s*.44,s*.40,s*.075,s*.012); col(c,roof); c.fill(); words(c,sign,x,y-s*.387,s*.044,trim)
    c.arc(x,y-s*.54,s*.035,0,7); col(c,trim); c.fill(); c.arc(x,y-s*.54,s*.027,0,7); col(c,w); c.fill()
    for k in range(3): c.rectangle(x-s*(.13+.02*k),y+s*.018*k,s*(.26+.04*k),s*.02); col(c,mix(trim,wall2,.3+.2*k)); c.fill()
def hound(c,ph,h='b5743c',dk='6e4020',sit=False,patch_=True):
    """floppy-eared hound looking right, one eye closed for good; about 45 high; ph = run phase"""
    s=math.sin(ph); q=math.sin(ph+1.1)
    if sit:
        smooth(c,[(-20,0),(-22,-12),(-14,-26),(-2,-34),(7,-30),(9,-16),(8,0)]); col(c,h); c.fill(); tap(c,(5,-20),(8,-2),3,2.2,h); tap(c,(8,-1),(12,-1),2,1.6,'f4e4cc'); tap(c,(-14,-4),(-2,-2),5,2.4,mix(h,dk,.3)); c.move_to(-20,-4); c.curve_to(-32,-6-3*s,-34,-16-4*s,-30,-20-5*s); c.set_line_width(3); col(c,dk); c.stroke(); hx0,hy0=8,-38
    else:
        for x,a,l in ((-15,s,1),(13,-s,1),(-19,-q,0),(9,q,0)): k=(x+6*a,-9); tap(c,(x,-20),k,3.4,2.4,h if l else mix(h,dk,.5)); tap(c,k,(x+15*a-3,-2-4*max(0,a)),2.3,1.8,h if l else mix(h,dk,.5))
        smooth(c,[(-22,-30),(-8,-32),(10,-33),(20,-30),(21,-20),(10,-15),(-8,-19),(-21,-19)]); col(c,h); c.fill(); smooth(c,[(-12,-32),(2,-33),(6,-28),(-4,-24),(-13,-27)]); col(c,dk); c.fill(); c.move_to(-21,-28); c.curve_to(-30,-32,-34,-40+3*q,-32,-46+4*q); c.set_line_width(3); col(c,dk); c.stroke(); tap(c,(17,-28),(23,-37),5.4,4.6,h); hx0,hy0=25,-41
    c.save(); c.translate(hx0,hy0); smooth(c,[(-7,-6),(1,-9),(8,-5),(18,-1),(19,4),(10,6),(0,7),(-7,4)]); col(c,h); c.fill(); smooth(c,[(9,0),(18,-1),(19,4),(10,6),(6,4)]); col(c,'f4e4cc'); c.fill(); c.arc(18.6,.2,2.1,0,7); col(c,'1a1018'); c.fill()
    c.move_to(4,-2.4); c.curve_to(5.4,-1,7.4,-1,8.6,-2.6); c.set_line_width(1.2); col(c,'1a1018'); c.stroke()   # the closed eye
    e=3*q if not sit else 0; smooth(c,[(-5,-7),(0,-7),(1,2+e),(-4,12+e),(-9,9+e),(-9,-1)]); col(c,dk); c.fill(); c.restore(); c.move_to(hx0-8,hy0+9); c.line_to(hx0+1,hy0+11); c.set_line_width(2.6); col(c,'e0503c'); c.stroke()
def flies(fr,t,n,seed=1,y0=.4,y1=.85,h='e6ff7a',size=1,a=1,x0=0,x1=1):
    """fireflies: slow drift, soft on and off"""
    r=np.random.default_rng(seed)
    for _ in range(n):
        x,y,p,q=r.random(4); b=max(0,math.sin(t*(.7+.9*p)+q*20))**1.6; X=W*(x0+(x1-x0)*x)+S*.05*math.sin(t*(.35+p*.4)+q*9)+S*.02*math.sin(t*1.7+p*8); Y=H*(y0+(y1-y0)*y)+S*.03*math.sin(t*(.5+q*.4)+p*11); s_=S*(.010+.012*q)*size; glow(fr,X,Y,int(s_*2.4),h,.55*b*a); glow(fr,X,Y,int(s_*.8),'fffbd0',b*a)
def chandpts(n=150):
    """points of a chandelier, unit size, hanging from 0,0"""
    P=[(0,k*.03) for k in range(9)]
    for ry,rx,y,m in ((.055,.30,.36,22),(.10,.62,.62,44)):
        P+=[(math.cos(a)*rx,y+math.sin(a)*ry) for a in np.linspace(0,6.283,m,endpoint=False)]
        for a in np.linspace(0,6.283,8,endpoint=False): X,Y_=math.cos(a)*rx,y+math.sin(a)*ry; P+=[(X,Y_-.05),(X,Y_-.085)]; P+=[(X*k,.27+(Y_-.27)*k**2) for k in (.35,.7)]
    P+=[(math.cos(a)*.62*(1-k),.66+k*.34+math.sin(a)*.08*(1-k)) for k in (.35,.65,.92) for a in np.linspace(0,6.283,int(14*(1-k))+3,endpoint=False)]; return P
def topdance(c,b,pm,pw):
    """the couple from straight above, turning; b = beats"""
    a=b*math.pi/4; c.save(); c.rotate(a); sw=1+.08*math.sin(b*math.pi)
    c.save(); c.translate(11,0); c.rotate(-a*.0); m=16
    for k in range(m): q=k/m*6.283; r1=19*sw*(1+.05*math.sin(k*2.6+b)); c.move_to(0,0); c.curve_to(math.cos(q)*r1*.6-3*math.sin(q),math.sin(q)*r1*.6+3*math.cos(q),math.cos(q+.25)*r1,math.sin(q+.25)*r1,math.cos(q+.28)*r1,math.sin(q+.28)*r1); c.arc(0,0,r1,q+.28,q+.28+6.283/m+.02); c.close_path(); col(c,pw['top'] if k%2 else pw['top2']); c.fill()
    c.restore(); tap(c,(-8,9),(9,8),2.6,2.0,pm['top']); tap(c,(9,-8),(-7,-9),2.0,1.8,pw['skin'])
    c.save(); c.translate(-9,0); c.save(); c.scale(.62,1); c.arc(0,0,12,0,7); c.restore(); col(c,pm['top']); c.fill(); c.save(); c.scale(1,.86); c.arc(0,0,11.5,0,7); c.restore(); col(c,pm['cow']); c.fill(); c.save(); c.scale(1.1,.8); c.arc(0,0,6.6,0,7); c.restore(); col(c,pm['cow2']); c.fill(); c.save(); c.scale(1.1,.78); c.arc(0,0,5.7,0,7); c.restore(); col(c,mix(pm['cow'],'ffffff',.2)); c.fill(); c.move_to(-4.6,0); c.line_to(4.6,0); c.set_line_width(1.6); col(c,pm['cow2'],.8); c.stroke(); c.restore()
    c.save(); c.translate(10,0); c.scale(.7,1); c.arc(0,0,8.4,0,7); c.restore(); col(c,pw['skin']); c.fill(); c.arc(10,0,6.6,0,7); col(c,pw['hair']); c.fill(); smooth(c,[(8,-6.4),(15,-6),(21,-2),(25,5+2*math.sin(b*3.14)),(20,4),(14,5.6),(8,6.4)]); c.fill(); c.restore()
def fiddle(c,s=1):
    c.save(); c.scale(s,s); smooth(c,[(0,-14),(9,-12),(10,-5),(5,0),(11,6),(12,16),(0,21),(-12,16),(-11,6),(-5,0),(-10,-5),(-9,-12)]); lin(c,-12,0,12,0,[(0,'e08a3c',1),(1,'8a3f1e',1)]); c.fill(); c.rectangle(-1.8,-44,3.6,40); col(c,'2a1620'); c.fill(); c.arc(0,-46,3,0,7); c.fill(); c.rectangle(-2.5,8,5,1.6); col(c,'f4e4cc'); c.fill()
    for s_ in (-1,1): c.move_to(s_*5,1); c.curve_to(s_*7,3,s_*4,5,s_*6,8); c.set_line_width(1); col(c,'2a1620'); c.stroke()
    [(c.move_to(k,-42),c.line_to(k,14),c.set_line_width(.35),col(c,'fff4dc',.8),c.stroke()) for k in (-1,0,1)]; c.restore()
