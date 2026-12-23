from kit import *
import kidlib as K
CAPB='5b7be0'
def lids(c,x,y,r,h='2b2140',w=5): c.new_sub_path(); c.arc(x,y-r*.3,r,.15*pi,.85*pi); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); col(c,h); c.stroke()
def face(c,t,seed,ex,ey,r,sing,cheek='ff9aa2'):
    """same faces as the other videos, slower blink and curved sleepy lids"""
    bl=SHUT[0] or ((t+seed*1.7)%5.3)<.2
    for s in (-1,1):
        if bl: lids(c,s*ex,ey,r*1.15,w=max(3,r*.5))
        else: circ(c,s*ex,ey,r,'2b2140'); circ(c,s*ex+r*.3,ey-r*.35,r*.36,'ffffff')
        ell(c,s*(ex+16),ey+24,13,8,cheek)
K.face=face
W_=lambda i,k:L[i][k][1]
def softsing(t):
    for l in L:
        for a in l:
            if a[1]-.02<=t<=max(a[2],a[1]+.5): return .2+.4*abs(math.sin((t-a[1])*4.2+.5))
    return 0
def glow(c,x,y,r,h='fff2b8',a=.5):
    g=C.RadialGradient(x,y,r*.2,x,y,r); q=hx(h); g.add_color_stop_rgba(0,*q,a); g.add_color_stop_rgba(1,*q,0); c.set_source(g); c.arc(x,y,r,0,2*pi); c.fill()
def nightcap(c,x,y,s,h=CAPB,dirn=1,t=0):
    c.save(); c.translate(x,y); c.scale(s*dirn,s); sw=6*math.sin(t*1.1)
    c.move_to(-62,0); c.curve_to(-52,-74,16,-116,84,-70); c.curve_to(112,-48,120,-14,116+sw,18); c.curve_to(96,-22,72,-34,62,0); c.close_path(); col(c,h); c.fill_preserve(); c.save(); c.clip(); col(c,'ffffff',.35)
    for k in range(4): c.save(); c.translate(-30+k*42,-20); c.rotate(.5); c.rectangle(-6,-110,12,190); c.fill(); c.restore()
    c.restore(); circ(c,116+sw,26,19,'ffffff'); box(c,-74,-12,148,28,14,'ffffff'); c.restore()
def moon(c,x,y,r,t,o=0,shut=False,cap=True,gl=1):
    glow(c,x,y,r*2.7,'fff0b0',.45*gl); s=r/100; c.save(); c.translate(x,y); c.rotate(.03*math.sin(t*.7)); c.scale(s,s); circ(c,0,0,100,'ffe9a3'); 
    c.save(); c.arc(0,0,100,0,2*pi); c.clip(); circ(c,-26,-20,112,'fff3c4'); c.restore()
    for a,b,q in ((-62,-34,11),(58,44,13),(66,-20,8),(-48,56,9)): circ(c,a,b,q,'f6dc8e')
    SHUT[0]=shut; face(c,t,6,34,0,10.5,o,'ffb59a'); SHUT[0]=False; mouth(c,30,o,17)
    if cap: nightcap(c,-4,-72,1.12,CAPB,1,t)
    c.restore()
def sky(c,t,top='2a2f78',mid='4a57b0',bot='9c93d8',n=70,seed=1,drift=0,ymax=720):
    g=C.LinearGradient(0,0,0,820)
    for p,h in ((0,top),(.55,mid),(1,bot)): g.add_color_stop_rgb(p,*hx(h))
    c.set_source(g); c.paint(); r=random.Random(seed)
    for k in range(n):
        x,y,q=1960*r.random(),ymax*r.random()**1.2,1.6+2.6*r.random(); c.arc((x-drift)%1960-20,y,q,0,2*pi); c.set_source_rgba(1,1,.9,.45+.3*math.sin(t*.9+k*2.1)); c.fill()
def star(c,x,y,r,h='ffe27a',rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.new_path()
    for k in range(10): a=-pi/2+k*pi/5; q=r if k%2==0 else r*.56; c.line_to(q*math.cos(a),q*math.sin(a))
    c.close_path(); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(r*.34); col(c,h); c.stroke_preserve(); c.fill(); c.restore()
def heart(c,x,y,s,h='ff8fb0',a=1):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(0,14); c.curve_to(-34,-8,-22,-34,0,-16); c.curve_to(22,-34,34,-8,0,14); c.close_path(); col(c,h,a); c.fill(); c.restore()
PAT=['ff9fb8','8fc7f7','ffd77a','a5dca0','c5aaf2','ffb98a']
def quilt(c,path,x,y,cw,ch,nx,ny,seed=0,rot=0):
    """fill a path with patchwork"""
    path(); c.save(); c.clip(); c.translate(x,y); c.rotate(rot)
    for i in range(nx):
        for j in range(ny):
            c.rectangle(i*cw,j*ch,cw+1,ch+1); col(c,PAT[(i*2+j*3+seed)%6]); c.fill()
            if (i+j)%2: star(c,(i+.5)*cw,(j+.5)*ch,min(cw,ch)*.15,'ffffff')
            else: circ(c,(i+.5)*cw,(j+.5)*ch,min(cw,ch)*.13,'ffffff')
    c.set_line_width(4); c.set_dash([10,9]); col(c,'ffffff',.75)
    for i in range(1,nx): c.move_to(i*cw,0); c.line_to(i*cw,ny*ch)
    for j in range(1,ny): c.move_to(0,j*ch); c.line_to(nx*cw,j*ch)
    c.stroke(); c.set_dash([]); c.restore(); c.new_path()
def pj(c,x,y,s,t,o=0,wave=0,hug=0,point=0,shut=False,who='bear',rot=0):
    """Bear in striped pyjamas and a nightcap; y = ground"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.translate(0,-180); F='b9744a'; SHUT[0]=shut
    q0=K.limb; K.limb=lambda *a:None; bear(c,t,0); K.limb=q0
    c.save(); rr(c,-62,40,124,128,58); c.clip(); col(c,'9fd0ff'); c.paint(); col(c,'ffffff')
    for k in range(6): c.rectangle(-70,52+k*22,140,9)
    c.fill(); c.restore(); [circ(c,0,84+k*30,6,'ffd23f') for k in range(3)]
    P='8cc2f5'
    if hug: [ (limb(c,q*52,84,q*62,122,30,P),limb(c,q*62,122,-q*14,112+q*8,28,F)) for q in (-1,1)]
    else:
        limb(c,-54,84,-78,132,30,P); circ(c,-80,138,16,F)
        if wave: a=16*math.sin(t*3.2); limb(c,52,82,102+a,14,30,P); circ(c,105+a,4,18,F)
        elif point: limb(c,52,84,92,96,30,P); circ(c,100,98,19,F)
        else: limb(c,54,84,78,132,30,P); circ(c,80,138,16,F)
    bear(c,t,o,True); nightcap(c,-4,-52,.96,'e8708a',1,t); SHUT[0]=False; c.restore()
def bunnyhead(c,t,o=0,shut=False,cap=False):
    F,P='cdbcf5','ffc9dd'; SHUT[0]=shut
    for s in (-1,1): ell(c,s*28,-86,19,50,F,s*.2+.02*math.sin(t)); ell(c,s*28,-84,9,34,P,s*.2)
    circ(c,0,0,66,F); face(c,t,3,26,-4,9,o); ell(c,0,14,9,6,'e8628a'); mouth(c,29,o,12); SHUT[0]=False
def zzz(c,x,y,t,a=1,n=3,sz=44):
    for m in range(n):
        u=(t*.22+m/n)%1; q=math.sin(pi*u)*a
        if q>.03: txt(c,'z',x+80*u+16*math.sin(u*5),y-170*u,sz*(.8+.7*u),'ffffff','5b6fd6',.22,q)
def hill(c,y,am,per,ph,h,h2=None,base=1200):
    c.move_to(-60,base)
    for x in range(-60,2000,24): c.line_to(x,y-am*math.sin(x/per+ph)-am*.35*math.sin(x/per*2.3+ph*2))
    c.line_to(2000,base); c.close_path()
    if h2: g=C.LinearGradient(0,y-am,0,y+330); g.add_color_stop_rgb(0,*hx(h)); g.add_color_stop_rgb(1,*hx(h2)); c.set_source(g)
    else: col(c,h)
    c.fill()
def firefly(c,x,y,t,k): 
    a=.5+.5*math.sin(t*1.1+k*1.9); xx=x+40*math.sin(t*.4+k); yy=y+26*math.sin(t*.55+k*2); glow(c,xx,yy,34,'fff3a0',.55*a); circ(c,xx,yy,4.5,'fff7c4')
def grass(c,x,y,h,t=0,k=0,n=3): [limb(c,x+q*9,y,x+q*17+5*math.sin(t*.8+k),y-26,5,h) for q in range(-(n//2),n//2+1)]
def sleepytree(c,x,y,s,t,shut,o=0):
    sw=.012*math.sin(t*.8); c.save(); c.translate(x,y); c.rotate(sw); c.scale(s,s)
    c.move_to(-46,10); c.curve_to(-30,-60,-34,-160,-36,-230); c.line_to(36,-230); c.curve_to(34,-160,30,-60,50,10); c.close_path(); col(c,'80604f'); c.fill()
    for dx,dy,r in ((-120,-290,96),(120,-290,96),(-70,-390,104),(76,-392,104),(0,-440,96),(0,-300,130)): circ(c,dx,dy,r,'4f9d86')
    for dx,dy,r in ((-90,-330,70),(60,-400,72),(100,-300,58),(-20,-430,58)): circ(c,dx,dy,r,'5fb296')
    c.translate(0,-306); SHUT[0]=shut; face(c,t,8,40,0,12,o,'f7a59c'); SHUT[0]=False; mouth(c,34,o,18); c.restore()
def lantern(c,x,y,s,t):
    glow(c,x,y-50*s,230*s,'ffd98a',.5+.05*math.sin(t*2)); c.save(); c.translate(x,y); c.scale(s,s); c.arc(0,-104,24,pi,2*pi); c.set_line_width(7); col(c,'5a5480'); c.stroke(); box(c,-32,-104,64,16,6,'6f6896'); box(c,-28,-90,56,74,10,'ffe9a0'); ell(c,0,-50,10,18+1.5*math.sin(t*3),'ffb84a'); box(c,-34,-20,68,20,6,'6f6896'); c.restore()
def cloudb(c,x,y,s,h='ffffff',sh='dfe3fa'):
    c.save(); c.translate(x,y); c.scale(s,s)
    for off,hh in ((12,sh),(0,h)):
        for dx,dy,r in ((-150,0,72),(-70,-46,92),(40,-58,104),(140,-14,80),(-20,14,80),(80,22,72)): circ(c,dx,dy+off,r,hh)
    c.restore()
