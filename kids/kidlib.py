import sys,math,json,subprocess,random,numpy as np,cairocffi as C,cv2
from lines import load
cv2.setNumThreads(1)
W,H,FPS,DUR=1920,1080,30,112.0; pi=math.pi
L=load(); L[1][0][1]=12.05
BE=[b['time_s'] for b in json.load(open('beats.json'))['beats']]
cl=lambda x:min(1,max(0,x)); ez=lambda x:(lambda x:x*x*(3-2*x))(cl(x))
def back(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
def pulse(t):
    k=np.searchsorted(BE,t)-1
    return math.exp(-(t-BE[k])*7) if k>=0 else 0
def beatph(t):
    k=min(max(np.searchsorted(BE,t)-1,0),len(BE)-2); return k+cl((t-BE[k])/(BE[k+1]-BE[k]))
hx=lambda s:tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
# ---- motion
KF=[(0,380),(24.3,380),(26,0),(33.0,0),(34.4,400),(45.4,400),(45.9,1250),(47.2,1250),(47.7,130),(49.4,130),(50.2,400),(58.2,400),(59.9,0),(66.6,0),(68,400),(78.9,400),(79.4,1250),(80.8,1250),(81.3,130),(82.9,130),(83.7,380),(89.6,330),(91.8,0),(200,0)]
T=np.arange(0,120,1/240); V=np.interp(T,*zip(*KF)); XX=np.concatenate([[0],np.cumsum(V)[:-1]/240])
X=lambda t:float(np.interp(t,T,XX))
BX=700
HILLS=[(X(43.4)+BX,170,520),(X(77.1)+BX,170,520)]
def gy(wx): return 775-sum(a*math.exp(-((wx-c)/w)**2) for c,a,w in HILLS)
def busx(t):
    x=BX-1500*(1-ez((t-5.6)/4.2))
    if t>95.6: x+=1700*((t-95.6)/4.2)**2
    return x
STOP1,STOP2,HOME=X(26)+BX+470,X(60)+BX+470,X(92)+BX+640
# ---- drawing helpers
def col(c,h,a=1): c.set_source_rgba(*hx(h),a)
def circ(c,x,y,r,h=None): c.new_sub_path(); c.arc(x,y,r,0,2*pi); (h and (col(c,h),c.fill()))
def ell(c,x,y,rx,ry,h,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(rx,ry); c.arc(0,0,1,0,2*pi); c.restore(); col(c,h); c.fill()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-pi/2,0); c.arc(x+w-r,y+h-r,r,0,pi/2); c.arc(x+r,y+h-r,r,pi/2,pi); c.arc(x+r,y+r,r,pi,1.5*pi); c.close_path()
def box(c,x,y,w,h,r,hh): rr(c,x,y,w,h,r); col(c,hh); c.fill()
def txt(c,s,x,y,sz,fill,out='1d2b5a',ow=.17,scale=1,rot=0,center=True):
    c.save(); c.select_font_face('Baloo 2',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(sz)
    w=c.text_extents(s)[4]; c.translate(x+(0 if center else w/2),y); c.rotate(rot); c.scale(scale,scale); c.move_to(-w/2,sz*.3); c.text_path(s)
    c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(sz*ow); col(c,out); c.stroke_preserve(); col(c,fill); c.fill(); c.restore()
def twidth(c,s,sz):
    c.select_font_face('Baloo 2',C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD); c.set_font_size(sz); return c.text_extents(s)[4]
def limb(c,x0,y0,x1,y1,w,h): c.move_to(x0,y0); c.line_to(x1,y1); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(w); col(c,h); c.stroke()
SHUT=[False]
def face(c,t,seed,ex,ey,r,sing,cheek='ff9aa2'):
    bl=SHUT[0] or ((t+seed*1.7)%3.7)<.13
    for s in (-1,1):
        if bl: c.move_to(s*ex-r,ey); c.line_to(s*ex+r,ey); c.set_line_width(5); col(c,'2b2140'); c.stroke()
        else: circ(c,s*ex,ey,r,'2b2140'); circ(c,s*ex+r*.3,ey-r*.35,r*.36,'ffffff')
        ell(c,s*(ex+16),ey+24,13,8,cheek)
def mouth(c,y,o,w=20):
    if o>.15:
        c.save(); c.translate(0,y); c.scale(w,8+18*o); c.arc(0,0,1,0,pi); c.close_path(); c.restore(); col(c,'8c2f4b'); c.fill(); ell(c,0,y+5+10*o,w*.5,4+4*o,'ff7d8d')
    else: c.arc(0,y-10,w,.2*pi,.8*pi); c.set_line_width(5); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'2b2140'); c.stroke()
def bear(c,t,o,head=False,wave=0,arms=0):
    F,D,M='b9744a','8f5433','f3d3ae'
    if not head:
        for s in (-1,1): ell(c,s*32,168,26,17,D)
        box(c,-62,40,124,128,58,F); ell(c,0,108,40,46,M)
        box(c,-62,64,124,46,14,'3aa0e8')
        for s in (-1,1):
            a=(wave if s>0 else 0)
            if arms: limb(c,s*52,82,s*(96),18-arms*30,30,F)
            elif a: limb(c,52,82,102+16*math.sin(t*9),10,30,F)
            else: limb(c,s*54,84,s*78,132,30,F)
    for s in (-1,1): circ(c,s*56,-52,28,F); circ(c,s*56,-52,15,M)
    circ(c,0,0,76,F); ell(c,0,26,38,29,M); face(c,t,1,29,-12,9,o); ell(c,0,12,13,9,'2b2140'); mouth(c,30,o,15)
def duck(c,t,o,head=False,wave=0,arms=0):
    F,D='ffffff','dfe8f5'
    if not head:
        for s in (-1,1): ell(c,s*26,168,28,12,'ff9d2e')
        ell(c,0,108,66,62,F); 
        for s in (-1,1):
            if arms: limb(c,s*50,92,s*98,34-arms*30,30,D)
            elif wave and s>0: limb(c,50,92,100+16*math.sin(t*9+1),22,30,D)
            else: limb(c,s*52,92,s*76,134,30,D)
        c.move_to(-34,52); c.line_to(34,52); c.line_to(0,84); c.close_path(); col(c,'e84f5f'); c.fill()
    limb(c,0,-60,10,-92,12,F); limb(c,-4,-60,-14,-86,12,F); circ(c,0,0,70,F); face(c,t,2,28,-14,9,o,'ffc2c8')
    if o>.15: ell(c,0,28+6*o,30,10+8*o,'d9731a')
    ell(c,0,16,37,14,'ff9d2e')
def bunny(c,t,o):
    F,P='c9b6f2','ffc9dd'
    for s in (-1,1): ell(c,s*28,-86,19,50,F,s*.16+.04*math.sin(t*5)); ell(c,s*28,-84,9,34,P,s*.16)
    circ(c,0,0,66,F); face(c,t,3,26,-8,9,o); ell(c,0,12,9,6,'e8628a'); mouth(c,28,o,13)
    c.arc(0,-26,64,pi,2*pi); c.close_path(); col(c,'2f6fd0'); c.fill(); box(c,-70,-34,140,16,8,'1f4f9e')
def bus(c,t,spin,pas,o,bounce):
    # origin: ground under bus centre; body 640x300
    for wx in (-190,200): pass
    c.save(); c.translate(0,-bounce)
    box(c,-330,-370,650,300,54,'ffcf2b'); rr(c,-330,-370,650,300,54); c.save(); c.clip(); col(c,'ffe37a'); c.rectangle(-330,-370,650,30); c.fill(); col(c,'f59f1e'); c.rectangle(-330,-150,650,26); c.fill(); col(c,'f7b81f'); c.rectangle(-330,-100,650,40); c.fill(); c.restore()
    wins=[(-300,150),(-135,150),(150,150)]
    for i,(x,w) in enumerate(wins):
        c.save(); rr(c,x,-335,w,150,26); col(c,'bfeaff'); c.fill_preserve(); c.clip()
        col(c,'ffffff',.5); c.move_to(x+20,-180); c.line_to(x+80,-340); c.line_to(x+115,-340); c.line_to(x+55,-180); c.fill()
        who=[pas.get('bear'),pas.get('duck'),1][i]
        if who:
            c.save(); c.translate(x+w/2,-238+(1-back(who))*170+7*math.sin(beatph(t)*pi*2+i)); c.rotate(.09*math.sin(beatph(t)*pi+i)); c.scale(.8,.8)
            (bear(c,t,o,True) if i==0 else duck(c,t,o,True) if i==1 else (c.translate(0,14),c.scale(.92,.92),bunny(c,t,o))); c.restore()
        c.restore(); rr(c,x,-335,w,150,26); c.set_line_width(10); col(c,'3b4a7a'); c.stroke()
    rr(c,32,-335,100,262,22); col(c,'ffe37a'); c.fill_preserve(); c.set_line_width(8); col(c,'3b4a7a'); c.stroke(); box(c,46,-320,72,110,14,'bfeaff'); circ(c,112,-180,8,'3b4a7a')
    txt(c,'G9 KIDS',-62,-128,50,'ffffff','3b4a7a',.22)
    circ(c,306,-128,24,'fff7c9'); circ(c,306,-128,14,'ffffff'); box(c,286,-86,56,22,10,'9aa6c4'); box(c,-350,-86,40,22,10,'9aa6c4'); circ(c,-318,-160,13,'f0524f')
    c.restore()
    for wx in (-195,205):
        circ(c,wx,-54,64,'2f3654'); circ(c,wx,-54,34,'e9eef8')
        for k in range(5): a=spin+k*2*pi/5; circ(c,wx+20*math.cos(a),-54+20*math.sin(a),6,'8f9cc0')
        circ(c,wx,-54,10,'8f9cc0')
def tree(c,x,y,s,h='4fb35a',k=0):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-14,-90,28,95,8,'9a6440'); 
    if k%3==1: 
        for j in range(3): c.move_to(-70+j*12,-70-j*55); c.line_to(70-j*12,-70-j*55); c.line_to(0,-170-j*50); c.close_path(); col(c,h); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(16); c.stroke_preserve(); c.fill()
    else:
        for dx,dy,r in ((-46,-120,48),(46,-120,48),(0,-165,58),(0,-110,50)): circ(c,dx,dy,r,h)
        if k%3==2:
            for dx,dy in ((-40,-130),(30,-160),(48,-105),(-5,-105)): circ(c,dx,dy,9,'f0524f')
    c.restore()
def flower(c,x,y,h,s=1):
    limb(c,x,y,x,y-26*s,5,'3f9a4d')
    for k in range(5): a=k*2*pi/5; circ(c,x+9*s*math.cos(a),y-32*s+9*s*math.sin(a),7*s,h)
    circ(c,x,y-32*s,6*s,'ffd84a')
def house(c,x,y,body,roof,s=1,lit=0):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-130,-190,260,195,14,body); c.move_to(-165,-180); c.line_to(0,-310); c.line_to(165,-180); c.close_path(); col(c,roof); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(16); c.stroke_preserve(); c.fill()
    box(c,-34,-110,68,115,16,'8a5a3c'); circ(c,18,-50,6,'ffd84a')
    for dx in (-100,48): box(c,dx,-150,52,52,8,'ffe58a' if lit else 'cdeeff'); c.rectangle(dx+23,-150,6,52); c.rectangle(dx,-127,52,6); col(c,'ffffff'); c.fill()
    c.restore()
def cloud(c,x,y,s,a=1):
    for dx,dy,r in ((-70,0,40),(-20,-26,56),(44,-12,46),(86,8,32)): c.new_sub_path(); c.arc(x+dx*s,y+dy*s,r*s,0,2*pi)
    c.rectangle(x-70*s,y,156*s,40*s); col(c,'ffffff',a); c.fill()
def grad(c,top,bot):
    g=C.LinearGradient(0,0,0,800); g.add_color_stop_rgb(0,*top); g.add_color_stop_rgb(1,*bot); c.set_source(g); c.paint()
mix=lambda a,b,k:tuple(p+(q-p)*k for p,q in zip(hx(a),hx(b)))
def mh(a,b,k): return ''.join('%02x'%int(255*v) for v in mix(a,b,k))
logo=C.ImageSurface.create_from_png('logo.png')
def sing(t):
    for l in L:
        for w in l:
            if w[1]-.02<=t<=max(w[2],w[1]+.18): return .35+.65*abs(math.sin((t-w[1])*11+.6))
    return 0
