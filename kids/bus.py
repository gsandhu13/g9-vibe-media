import sys,math,json,subprocess,random,numpy as np,cairocffi as C,cv2
from lines import load
cv2.setNumThreads(1)
W,H,FPS,DUR=1920,1080,30,108.4; pi=math.pi
L=load(); L[1][0][1]=16.35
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
def face(c,t,seed,ex,ey,r,sing,cheek='ff9aa2'):
    bl=((t+seed*1.7)%3.7)<.13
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
POP={'vroom':'ff7a3d','zoom':'2f9bff','bear':'b9744a','duck':'ff9d2e','beep':'f0524f','home':'8a5bd6','fast':'f0524f','slow':'2f9bff','bye':'2f9bff'}
POPS=[(w[1],''.join(ch for ch in w[0] if ch.isalpha()),i,j) for i,l in enumerate(L) for j,w in enumerate(l) if ''.join(ch for ch in w[0].lower() if ch.isalpha()) in POP and i not in (4,12,19)]
def frame(t,surf):
    c=C.Context(surf); x=X(t); ev=ez((t-83)/7); p=pulse(t); o=sing(t)
    grad(c,mix('58c4ff','3c4aa8',ev),mix('d8f4ff','ffb58c',ev))
    if ev>.3:
        r=random.Random(4)
        for _ in range(60): c.new_sub_path(); c.arc(r.random()*W,r.random()*420,1.5+2*r.random(),0,2*pi); c.set_source_rgba(1,1,1,(ev-.3)*(.5+.5*math.sin(t*3+_))); c.fill()
    # sun
    for k in range(6): cx=(k*430+90-x*.06-t*9)%2580-300; cloud(c,cx,130+(k*97)%190,.8+.14*(k%3),.95-.35*ev)
    sy=190+330*ev; c.save(); c.translate(250,sy); c.rotate(t*.25)
    for k in range(12): c.save(); c.rotate(k*pi/6); c.move_to(-16,-112); c.line_to(16,-112); c.line_to(0,-150-14*p); c.close_path(); col(c,'ffd23f'); c.fill(); c.restore()
    c.restore(); c.save(); c.translate(250,sy); circ(c,0,0,98,'ffd84a'); face(c,t,4,32,-8,10,0,'ffab5c'); mouth(c,24,o*.8,22); c.restore()
    # hills
    for par,base,amp,h1,h2 in ((.12,600,60,'a7e08d','8f8fc9'),(.28,680,46,'7fcf72','6f9f86')):
        c.move_to(0,H)
        for sx in range(0,W+41,40): wx=sx+x*par; c.line_to(sx,base-amp*math.sin(wx/310)-amp*.5*math.sin(wx/137+1))
        c.line_to(W,H); c.close_path(); col(c,mh(h1,h2,ev*.8)); c.fill()
    par=.55; i0=int((x*par-300)//330)
    for i in range(i0,i0+9):
        sx=i*330-x*par; r=random.Random(i*7+1)
        if r.random()<.33: house(c,sx,742,r.choice(['ffd9c2','fff0b8','cfe8ff','ffd0e0']),r.choice(['ef6b5b','4a8fe0','8a5bd6','3fa66a']),.62,ev>.5)
        else: tree(c,sx,745,.85+.35*r.random(),mh(r.choice(['4fb35a','3fa66a','74c365']),'3d7f6a',ev*.6),r.randrange(3))
    # ground + road
    lift=lambda sx:gy(sx+x)
    def strip(d,h):
        c.move_to(0,H)
        for sx in range(0,W+31,30): c.line_to(sx,lift(sx)+d)
        c.line_to(W,H); c.close_path(); col(c,h); c.fill()
    strip(-45,mh('66bf5c','4c8f63',ev*.7))
    i0=int((x-200)//210)
    for i in range(i0,i0+12):
        r=random.Random(i*3+5); sx=i*210-x+r.random()*80
        if not any(abs(i*210+100-q)<420 for q in (STOP1,STOP2,HOME)): flower(c,sx,lift(sx)-28,r.choice(['ff7da8','ffffff','ff9d2e','b48cf2']),1.2)
    # park + pond
    for wx,kind in ((X(55.4)+1250,'park'),(X(57.1)+1400,'pond')):
        sx=wx-x
        if -600<sx<2500:
            y=lift(sx)-34
            if kind=='park':
                limb(c,sx-150,y,sx-150,y-210,16,'e84f5f'); limb(c,sx-90,y,sx-90,y-210,16,'e84f5f'); limb(c,sx-150,y-60,sx-90,y-60,10,'ffd84a'); limb(c,sx-150,y-125,sx-90,y-125,10,'ffd84a'); limb(c,sx-90,y-200,sx+110,y-10,40,'3aa0e8'); tree(c,sx+260,y+4,1.3,'4fb35a',2)
            else:
                ell(c,sx,y+2,270,44,'5cc3f0'); ell(c,sx-20,y-6,200,24,'8fdcff')
                for k in range(4): limb(c,sx-240+k*16,y+4,sx-246+k*18+6*math.sin(t*2+k),y-90-k%2*30,8,'3f9a4d'); ell(c,sx-246+k*18+6*math.sin(t*2+k),y-96-k%2*30,8,22,'8f5433')
                ell(c,sx+90,y-6,40,12,'3fa66a'); circ(c,sx+90+5*math.sin(t*3),y-32,20,'74c365')
    strip(0,'5b6484' if ev<.5 else mh('5b6484','4b5278',ev)); strip(0,mh('5b6484','4b5278',ev))
    c.move_to(0,lift(0))
    for sx in range(0,W+31,30): c.line_to(sx,lift(sx))
    c.set_line_width(12); col(c,'e8ecf7'); c.stroke()
    i0=int(x//180)
    for i in range(i0-1,i0+13): a,b=i*180-x,i*180-x+90; c.move_to(a,lift(a)+82); c.line_to(b,lift(b)+82); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffe37a'); c.stroke()
    # stops
    for wx in (STOP1,STOP2):
        sx=wx-x+150
        if -300<sx<2300: y=lift(sx)-6; limb(c,sx,y,sx,y-300,14,'8f9cc0'); box(c,sx-62,y-390,124,104,22,'2f6fd0'); txt(c,'BUS',sx,y-338,50,'ffffff','1f4f9e',.12)
    if 88<t: house(c,HOME+330-x,lift(HOME+330-x)-28,'ffe9c9','ef6b5b',1.5,1); tree(c,HOME+690-x,lift(0)-26,1.4,'3d8f6a',0)
    # characters on ground
    bx=busx(t); by=lift(bx)+34
    hop=lambda s:abs(math.sin(beatph(t)*pi))*s
    def actor(fn,wx,tin,wave):
        sx=wx-x; 
        if sx<-200 or sx>2200: return
        gyy=lift(sx)-6; k=cl((t-tin)/.95)
        if k>=1: return
        tx,ty=bx+80,by-240; px=sx+(tx-sx)*ez(k); py=gyy-205+(ty-gyy+205)*k-230*math.sin(pi*k)-(hop(26) if k==0 else 0); s=1.2*(1-.55*ez((k-.45)/.55))
        c.save(); c.translate(px,py); c.scale(s,s); fn(c,t,o,False,wave,1 if k>0 else 0); c.restore()
    if t<31.4: actor(bear,STOP1,30.3,1)
    if 40<t<65: actor(duck,STOP2,63.9,1)
    def friends():
        if t>92.1:
            for fn,dx,t0 in ((bear,-20,92.1),(duck,-250,92.5)):
                k=cl((t-t0)/.9); 
                if k<=0: continue
                sx=HOME+dx-x+130; gyy=lift(sx)-6; x0=BX+80; px=x0+(sx-x0)*ez(k); py=gyy-205-230*math.sin(pi*k)-(hop(24) if k==1 else 0); s=.65+.55*k
                c.save(); c.translate(px,py); c.scale(s,s); fn(c,t,o,False,1,0); c.restore()
    if t>=94.5: friends()
    # bus
    v=float(np.interp(t,T,V)); slope=math.atan2(lift(bx+190)-lift(bx-190),380)
    pas={'bear':cl((t-31.1)/.5) if t<92.2 else 0,'duck':cl((t-64.7)/.5) if t<92.6 else 0}
    if t>5.4 and bx<2400:
        if v>900:
            for k in range(7): yy=by-90-k*45; a=(t*3000+k*517)%700; limb(c,bx-380-a,yy,bx-470-a,yy,9,'ffffff')
        if v>150 or t<9.8:
            for k in range(3): q=(t*1.6+k/3)%1; c.new_sub_path(); c.arc(bx-365-q*110,by-70-q*50,14+26*q,0,2*pi); c.set_source_rgba(1,1,1,.75*(1-q)); c.fill()
        c.save(); c.translate(bx,by); c.rotate(slope); s=1+.012*p; c.scale(1.05/s,1.05*s); bus(c,t,(x+bx)/64,pas,o,6*p+(3*math.sin(t*40) if v>900 else 0)); c.restore()
    if t<94.5: friends()
    # claps + notes in choruses
    for a,b in ((35.4,37.9),(68.9,71.4)):
        q=ez((t-a)/.25)*ez((b-t)/.25)
        if q>0:
            g=34+70*abs(math.cos(beatph(t)*pi))
            for s in (-1,1):
                c.save(); c.translate(1500+s*g,360); c.scale(s*q*1.25,q*1.25); c.rotate(-.12)
                box(c,-34,20,60,70,20,'3aa0e8'); box(c,-40,-70,64,110,30,'ffd2a8'); 
                for z in range(3): limb(c,-26+z*18,-60,-26+z*18,-104+abs(z-1)*10,18,'ffd2a8')
                c.restore()
            if g<50: 
                for k in range(8): an=k*pi/4; limb(c,1500+100*math.cos(an),340+130*math.sin(an),1500+135*math.cos(an),340+170*math.sin(an),10,'ffd84a')
    for a,b in ((37.9,41.6),(71.4,75.2),(8,16)):
        for k in range(9):
            q=((t*.45+k/9)%1); f=ez((t-a)/.5)*ez((b-t)/.5)*math.sin(pi*q)
            if f>0: nx=180+k*200; ny=560-q*380; h=['ff7a3d','2f9bff','8a5bd6','f0524f','3fa66a'][k%5]; c.save(); c.translate(nx,ny); c.rotate(.3*math.sin(t*3+k)); c.scale(f,f); ell(c,0,0,20,15,h,-.4); limb(c,16,-4,16,-70,8,h); limb(c,16,-70,42,-54,10,h); c.restore()
    # pop words
    for s,w,i,j in POPS:
        k=(t-s)/.85
        if 0<=k<1 and s>5.6: q=back(k*3.2)*ez((1-k)*4); ox=bx+(j%3-1)*190+60 if bx<1700 else 1200; txt(c,w.capitalize()+'!',ox,by-500-60*k-(j%2)*50,112,'ffffff',POP[w.lower()],.3,max(q,.01),.08*(1 if j%2 else -1))
    # title
    q=back((t-4.4)/.5)*ez((5.9-t)/.3)
    if t>4.4 and q>0.01: txt(c,'G9 Kids!',960,430,250,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    q=back((t-.5)/.6)*ez((4.2-t)/.3)
    if .5<t<4.2 and q>.01: txt(c,'Sing along!',960,430,190,'ffffff','ff7a3d',.2,q,.03*math.sin(t*5))
    q=back((t-7.2)/.6)*ez((15.9-t)/.35)
    if t>7.2 and q>.01: txt(c,'The Little',960,170,130,'ffffff','2f6fd0',.2,q); txt(c,'Yellow Bus',960,300,190,'ffd84a','2f6fd0',.2,q,.02*math.sin(t*3))
    q=back((t-100.6)/.6)
    if t>100.6: txt(c,'Bye bye!',700,250,210,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*4)); txt(c,'G9 Kids',700,430,130,'ffffff','ff7a3d',.22,back((t-101.2)/.6) if t>101.2 else .01)
    # lyrics
    for i,l in enumerate(L):
        if i in (0,21): continue
        s=l[0][1]-.25; e=min(l[-1][2]+.7,(L[i+1][0][1]-.25) if i+1<len(L) else 1e9)
        if s<=t<e:
            ws=[w[0] for w in l]; sz=88; tot=twidth(c,' '.join(ws),sz)
            rows=[(0,len(ws))]
            if tot>1650: 
                m=next((n+1 for n,w in enumerate(ws) if w[-1] in ',?' and n>2),len(ws)//2); rows=[(0,m),(m,len(ws))]
            for ri,(a,b) in enumerate(rows):
                sp=twidth(c,'n n',sz)-2*twidth(c,'n',sz); wd=[twidth(c,w,sz) for w in ws[a:b]]; xx=960-(sum(wd)+sp*(b-a-1))/2; y=(1000 if len(rows)==1 else 938+ri*96)
                for w,k in zip(l[a:b],wd):
                    on=w[1]-.03<=t; q=math.exp(-max(0,t-w[1])*6) if on else 0
                    txt(c,w[0],xx+k/2,y-14*q,sz,'ffd84a' if on else 'ffffff','1d2b5a',.2,1+.13*q); xx+=k+sp
    c.save(); s=128/1482; c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.get_source().set_filter(C.FILTER_GOOD); c.paint(); c.restore()
    f=min(ez(t/.5),ez((DUR-t)/.8))
    if f<1: c.set_source_rgba(1,1,1,1-f); c.paint()
    surf.flush()
SF=C.ImageSurface(C.FORMAT_RGB24,W,H)
def arr(t): frame(t,SF); return np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for t in map(float,sys.argv[2:]): cv2.imwrite(f'st_{t:06.1f}.jpg',arr(t)[...,:3])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(arr(k/FPS).tobytes())
        p.stdin.close(); p.wait()
