from kit import *
DUR=118.4
L[1][0][1]=14.35
SC=['f0433f','ffc21f','37b24d','2f7bea','9a4fd0']   # scarf of penguin 0..4; the right-hand one leaves each time
bp=lambda t:beatph(t)/2
QUOTE=(21.5,23.2)
def sg(t): return 0 if QUOTE[0]<t<QUOTE[1] else sing(t)
NAVY,NAV2='2c3f72','3d5591'
def head(c,t,i,o,look=0,shut=False):
    circ(c,0,0,80,NAVY)
    for s in (-1,1): ell(c,s*27,-2,36,44,'ffffff')
    ell(c,0,30,48,34,'ffffff'); c.move_to(-10,-78); c.curve_to(-14,-100,4,-108,16,-100); c.curve_to(6,-96,8,-86,12,-76); c.close_path(); col(c,NAVY); c.fill()
    SHUT[0]=shut; c.save(); c.translate(look*9,0); face(c,t,i+1,28,-8,10,o); 
    if o>.15: ell(c,0,24+5*o,17,8+9*o,'d9731a')
    c.move_to(-24,12); c.curve_to(-10,2,10,2,24,12); c.curve_to(14,28,-14,28,-24,12); c.close_path(); col(c,'ff9d2e'); c.fill(); c.restore(); SHUT[0]=False
def flip(c,x,y,a,s):
    c.save(); c.translate(x,y); c.rotate(a); ell(c,0,52,21,62,NAV2,0); c.restore()
def penguin(c,t,i,o=0,wave=0,arms=0,look=0,shut=False,feet=0,holdr=None):
    """origin at the feet"""
    for s in (-1,1): ell(c,s*34,-8-max(0,s*feet)*18,32,14,'ff9d2e')
    ell(c,0,-108,84,108,NAVY); ell(c,0,-94,60,88,'ffffff')
    la=1.0+1.25*arms if arms else .28; ra=la
    if wave: ra=2.35+.35*math.sin(t*8)
    flip(c,-74,-160,la,1)
    c.save(); c.translate(0,-250); head(c,t,i,o,look,shut); c.restore()
    flip(c,74,-160,-ra,1)
    ell(c,0,-176,72,20,SC[i]); box(c,-52,-178,34,74,12,SC[i]); box(c,-52,-122,34,9,4,'ffffff')
def slider(c,t,i,o=0,shut=False):
    """belly pose, head right; origin on the ground under the middle"""
    for s in (0,1): ell(c,-150,-42-s*30,30,13,'ff9d2e',.5-s*.9)
    ell(c,-20,-62,135,62,NAVY); ell(c,-10,-42,118,42,'ffffff'); c.save(); c.translate(-20,-92); c.rotate(1.25); ell(c,0,48,19,58,NAV2); c.restore()
    c.save(); c.translate(104,-122); head(c,t,i,o,.4,shut); c.restore()
    c.save(); c.translate(72,-62); c.rotate(-.5); ell(c,0,0,66,18,SC[i]); c.restore()
# ---- the world pans: slide, then pond, tower, sunny ice, igloo
PAN=[(0,0),(14.0,0),(15.0,350),(18.2,2050),(19.2,2300),(32.7,2300),(34.0,4050),(50.8,4050),(52.4,5800),(70.75,5800),(72.1,7550),(86.0,7550),(88.0,9300),(300,9300)]
def pan(t):
    for (a,x),(b,y) in zip(PAN,PAN[1:]):
        if a<=t<=b:
            k=(t-a)/(b-a)
            return x+(y-x)*(k if 14<=t<=19.2 else ez(k))
    return PAN[-1][1]
G=770
spot=lambda n,i:960+(i-(n-1)/2)*290
# verses: n, first penguin exit start, re-centre, count words
CNT={5:4,10:3,15:2,24:5}
V=[(5,23.9),(4,42.95),(3,61.9),(2,80.9)]
def starf(c,x,y,r,a):
    for k in range(3): an=k*pi/3; limb(c,x-r*math.cos(an),y-r*math.sin(an),x+r*math.cos(an),y+r*math.sin(an),r*.28,'ffffff')
def note(c,x,y,s,h):
    if s<.02: return
    c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,22,16,h,-.4); limb(c,18,-4,18,-76,8,h); limb(c,18,-76,46,-58,11,h); c.restore()
def fish(c,x,y,s,t):
    if s<.02: return
    c.save(); c.translate(x,y); c.scale(s,s); c.rotate(.1*math.sin(t*9)); c.move_to(-50,0); c.line_to(-100,-36); c.line_to(-100,36); c.close_path(); col(c,'ff8a3d'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(12); c.stroke_preserve(); c.fill()
    ell(c,0,0,72,42,'ff8a3d'); ell(c,-4,14,50,22,'ffc08a'); circ(c,38,-8,9,'2b2140'); circ(c,41,-11,3.4,'ffffff'); c.arc(48,8,12,.3,1.7); c.set_line_width(4); col(c,'2b2140'); c.stroke(); c.restore()
def drum(c,x,y,s,t,hit=0):
    if s<.02: return
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-70,-46,140,96,16,'f0433f'); ell(c,0,50,70,20,'f0433f')
    for k in range(5): limb(c,-60+k*30,-34,-45+k*30 if k<4 else 60,56,6,'ffe08a')
    ell(c,0,-46,74,24,'ffd84a'); ell(c,0,-48,62,18,'fff8e6')
    for sx in (-1,1): u=abs(math.sin(bp(t)*pi+(sx>0)*pi/2)) if hit else .5; limb(c,sx*70,-120-30*u,sx*24,-60-34*u,9,'b9744a'); circ(c,sx*24,-60-34*u,11,'ffffff')
    c.restore()
def snowball(c,x,y,r):
    if r>1: circ(c,x,y,r,'d3e3f8'); circ(c,x-r*.08,y-r*.08,r*.9,'ffffff'); ell(c,x-r*.3,y+r*.2,r*.12,r*.08,'d3e3f8'); ell(c,x+r*.3,y-r*.2,r*.1,r*.07,'d3e3f8')
def pillow(c,x,y,s,rot=0): 
    if s<.02: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); box(c,-80,-34,160,68,32,'ff9ac0'); box(c,-62,-24,124,34,17,'ffc2d9'); c.restore()
def bubble(c,x,y,s,fn):
    if s<=.02: return
    c.save(); c.translate(x,y); c.scale(s,s)
    for dx,dy,r in ((-90,0,70),(90,0,70),(0,-46,82),(0,40,78),(-50,-36,66),(52,-36,66)): circ(c,dx,dy,r,'ffffff')
    circ(c,-70,130,22,'ffffff'); circ(c,-96,176,13,'ffffff'); fn(); c.restore()
def igloo(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.arc(0,0,250,pi,2*pi); c.close_path(); col(c,'e8f3ff'); c.fill()
    c.save(); c.arc(0,0,250,pi,2*pi); c.close_path(); c.clip(); c.set_line_width(7); col(c,'b7d3f0')
    for k in range(1,5): c.move_to(-260,-k*56); c.line_to(260,-k*56)
    for k in range(5):
        for j in range(-3,4): xx=j*90+(45 if k%2 else 0); c.move_to(xx,-k*56); c.line_to(xx,-(k+1)*56)
    c.stroke(); c.restore(); c.arc(60,0,92,pi,2*pi); c.close_path(); col(c,'d3e6fa'); c.fill(); c.arc(60,0,68,pi,2*pi); c.close_path(); col(c,'4a679e'); c.fill(); c.restore()
def drift(c,x,y,w,h,hh='ffffff'):
    c.move_to(x-w,y); c.curve_to(x-w*.6,y-h*1.3,x-w*.1,y-h*1.2,x+w*.1,y-h); c.curve_to(x+w*.4,y-h*1.15,x+w*.7,y-h*.7,x+w,y); c.close_path(); col(c,hh); c.fill()
def world(c,t,X):
    sun=ez((t-39.9)/1.6); grad(c,mix('8fc6f2','5ab8ff',sun),mix('e4f2ff','e6f7ff',sun))
    for k in range(5): cloud(c,(k*470+120-X*.05-t*7)%2500-250,120+(k*83)%150,.8+.12*(k%3),.95)
    # sun
    if sun>0:
        y=480-280*back(sun) if sun<1 else 200; c.save(); c.translate(250,y); c.rotate(t*.2)
        for k in range(12): c.save(); c.rotate(k*pi/6); c.move_to(-16,-112); c.line_to(16,-112); c.line_to(0,-152); c.close_path(); col(c,'ffd23f'); c.fill(); c.restore()
        c.restore(); c.save(); c.translate(250,y); circ(c,0,0,98,'ffd84a'); face(c,t,4,32,-8,10,0,'ffab5c'); mouth(c,24,sg(t)*.7,22); c.restore()
    for par,base,w,h1,h2 in ((.12,640,360,'b7d4f5','e6f1ff'),(.25,690,300,'9cc3ee','d8e9fd')):
        off=X*par
        for i in range(int(off//w)-1,int(off//w)+9):
            r=random.Random(i*5+int(w)); x=i*w-off+w/2; hh=150+170*r.random(); hw=w*.72
            c.move_to(x-hw,base+80); c.line_to(x-30,base-hh); c.line_to(x+34,base-hh+14); c.line_to(x+hw,base+80); c.close_path(); col(c,h1); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(30); c.stroke_preserve(); c.fill()
            c.move_to(x-hw*.32,base-hh*.62); c.line_to(x-30,base-hh); c.line_to(x+34,base-hh+14); c.line_to(x+hw*.36,base-hh*.58); c.line_to(x+hw*.12,base-hh*.7); c.line_to(x-hw*.06,base-hh*.52); c.close_path(); col(c,h2); c.stroke_preserve(); c.fill()
    c.move_to(-400,1400); 
    for x in range(-400,2400,40): c.line_to(x,735+12*math.sin((x+X*.8)/210)+7*math.sin((x+X*.8)/83))
    c.line_to(2400,1400); c.close_path(); col(c,'dcebfd'); c.fill()
    for i in range(int(X*.8//520)-1,int(X*.8//520)+6):
        x=i*520-X*.8+200; r=random.Random(i*11)
        if r.random()<.75: ptree(c,x,745,.75+.35*r.random())
    # ground
    c.move_to(-400,1500)
    for x in range(-400,2400,40): c.line_to(x,G-22+8*math.sin((x+X)/260))
    c.line_to(2400,1500); c.close_path(); col(c,'f7fbff'); c.fill()
    for i in range(int(X//310)-1,int(X//310)+8): x=i*310-X; ell(c,x+80,G+80+(i*37)%60,74,9,'dfebfb'); ell(c,x+210,G+170+(i*53)%90,54,8,'dfebfb')
def ptree(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-13,-50,26,60,8,'8a5a3c')
    for j in range(3):
        for h,dy,k in (('3f9a72',0,1),('ffffff',-26,.62)):
            w=(96-j*22)*k; y0=-46-j*62+(dy if k<1 else 0)*1.1; c.move_to(-w,y0); c.line_to(w,y0); c.line_to(0,-150-j*62); c.close_path(); col(c,h); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(12); c.stroke_preserve(); c.fill()
    c.restore()
def who(t):
    """x, state for each penguin"""
    out=[]
    n=5
    for i in range(5):
        x=spot(5,i); st='stand'
        for m,(k,ws) in enumerate(V):
            if t<ws: break
            if i<k-1: x=spot(k,i)+(spot(k-1,i)-spot(k,i))*ez((t-ws-1.9)/1.5); mv=ws+1.9<t<ws+3.4; st='walk' if mv else 'stand'
            elif i==k-1: u=max(0,t-ws); x=spot(k,i)+200*u+75*u*u; st='leave' if x<2250 else 'gone'
        if t>97.3: st='back'; x=spot(5,i)
        out.append((x,st))
    return out
SHIFT=lambda t:150*ez((t-51.2)/1)*ez((70.9-t)/1)
CONF=['f0433f','ffc21f','37b24d','2f7bea','9a4fd0','ff8fb3']
def frame(t,surf):
    c=C.Context(surf); X=pan(t); slide=14.0<t<19.0; o=sg(t); b=bp(t); bob=abs(math.sin(b*pi)); c.save()
    if slide: k=ez((t-14)/.8)*ez((19-t)/.8); c.translate(960,540); c.rotate(.045*k); c.scale(1+.06*k,1+.06*k); c.translate(-960,-540)
    world(c,t,X)
    if t>102.3:
        f=ez((t-102.3)/.8)*ez((117.6-t)/1)
        for k in range(44): r=random.Random(k+90); u=(r.random()+(t-102.3)*(.09+.05*r.random())); y=-40+1000*(u%1); c.save(); c.translate(40+1840*r.random()+40*math.sin(t*1.2+k),y); c.rotate(t*1.4+k); box(c,-13*f,-9*f,26*f+.1,18*f+.1,5*f,CONF[k%6]); c.restore()
    # --- set pieces, at world offsets
    px=4050-X                              # pond
    if abs(px)<2100: ell(c,960+px,G+30,830,112,'bfe0f8'); ell(c,960+px,G+24,800,98,'d9f1ff'); [limb(c,960+px+a,G+20+d,960+px+a+130,G+4+d,8,'ffffff') for a,d in ((-560,40),(-120,70),(330,30),(120,0),(-380,-20))]
    tx=5800-X+480                          # snow tower
    if abs(5800-X)<2100:
        for j in range(7):
            q=1 if t>60 else cl((t-53.0-j*.55)/.4)
            if q>0:
                yy=G-6-j*82; sw=4*math.sin(t*1.4)*j/3; w=170-j*11; ys=yy-90*(1-q); xs=tx+sw+(1-q)*330; box(c,xs-w/2,ys-80,w,80,16,'c9e0f7'); box(c,xs-w/2,ys-80,w,68,16,'ffffff'); limb(c,xs-w*.2,ys-34,xs+w*.12,ys-34,6,'d3e3f8')
        if t>57: q=back((t-57)/.4); limb(c,tx,G-580,tx,G-580-90*q,8,'8a5a3c'); c.move_to(tx+4,G-580-90*q); c.line_to(tx+76*q,G-580-66*q); c.line_to(tx+4,G-580-42*q); c.close_path(); col(c,'f0433f'); c.fill()
    ix=7550-X                              # sunny ice rocks
    if abs(ix)<2100:
        for a,w,h in ((230,150,150),(1690,170,190)): 
            c.move_to(ix+a-w,G+10); c.line_to(ix+a-w*.6,G-h); c.line_to(ix+a+w*.3,G-h*1.15); c.line_to(ix+a+w,G+10); c.close_path(); col(c,'a9d8f5'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(24); c.stroke_preserve(); c.fill(); c.move_to(ix+a-w*.6,G-h); c.line_to(ix+a+w*.3,G-h*1.15); c.line_to(ix+a+w*.05,G-h*.5); c.line_to(ix+a-w*.35,G-h*.45); c.close_path(); col(c,'d9f1ff'); c.fill()
    gx=9300-X
    if abs(gx)<2100: igloo(c,gx+960,G-20,1.3)
    W5=who(t); PK=[(300,-1),(520,-1),None,(1420,1),(1640,1)]
    # --- hiding friends (verse 5): 1,2 behind left drift, 3,4 behind right drift
    hx={1:250,2:480,3:1450,4:1680}
    ITEM=lambda i,x,y,s: {4:lambda:fish(c,x,y,s,t),3:lambda:pillow(c,x,y,s*.8),2:lambda:snowball(c,x,y,62*s),1:lambda:drum(c,x,y,s*.85,t,1)}[i]()
    if 87<t<98.4:
        for i in (1,2,3,4):
            if t<97.3:
                pk=ez((t-93.6-.25*(i%3))/.5) if t>93 else 0; y=G+235-165*pk+6*math.sin(t*9+i)*pk
                if t>86.5: c.save(); c.translate(hx[i]+gx,y); penguin(c,t,i,0); c.restore()
    for i,(x,st) in enumerate(W5):
        if st=='gone': continue
        x+=SHIFT(t); y=G+20; rot=0; feet=0; wave=0; arms=0; look=0; oo=o; sh=False
        cnt=False
        if st=='back':
            k=cl((t-97.3-.06*i)/.75)
            if i: 
                y+=(230-0)*(1-ez(k*2))-150*math.sin(pi*k); x=hx[i]+(x-hx[i])*ez(k)
            else: x=960+(x-960)*ez(k); y-=60*math.sin(pi*k)
            arms=.9 if t<101.5 else (.35+.65*bob if t<106.6 else .15)
            if t>112.9: wave=1; arms=0
        elif i==0 and 86<t<=97.3: x=960+0*x
        if slide and t<18.75:
            dy=10*math.sin(t*7+i*1.4); en=ez((t-14.0)/.5)
            c.save(); c.translate(x-6,G+10+dy+(i%2)*78); c.rotate(.04*math.sin(t*6+i)); c.scale(.8,.8); slider(c,t,i,o); c.restore()
            for m in range(5): u=(t*2.6+m/5+i*.2)%1; circ(c,x-150-90*u,G+10+(i%2)*78-6-45*u,(20-12*u)*en+.1,'ffffff')
            continue
        panning=any(a<t<b2 for a,b2 in ((32.7,34.0),(50.8,52.4),(70.75,72.1),(86.0,88.0)))
        if st in ('walk','leave') or panning: rot=.13*math.sin(t*9+i); y-=14*abs(math.sin(t*9+i)); feet=math.sin(t*9+i)
        else: y-=16*bob*(.4 if t<14 else 1); rot=.05*math.sin(b*pi+i)
        if st=='leave': wave=1; oo=o
        for m,(k,ws) in enumerate(V):
            if ws+.5<t<ws+2.5 and i<k-1: wave=1
        # verse 2: dancing, napping
        if 34.0<t<42.9 and i<4:
            if i==3 and t>39.0:
                k=ez((t-39.1)/.6); up=ez((t-42.45)/.45)
                if up<1:
                    c.save(); c.translate(x-10,G+30); c.scale(1,1); pillow(c,130,-34,1.0*k*(1-up)+.01); c.translate(-30,-26*k); slider(c,t,i,0,True); c.restore()
                    for m in range(3):
                        u=(t*.6+m/3)%1; txt(c,'z',x+130+70*u+18*math.sin(u*6),G-220-150*u,46+40*u,'ffffff','2f7bea',.25,max(.01,math.sin(pi*u)*k))
                    continue
            elif t<41: rot=.17*math.sin(b*pi+(i%2)*pi); y-=26*abs(math.sin(b*pi)); arms=.35+.5*abs(math.sin(b*pi+i)); feet=math.sin(b*pi)
        if 52.6<t<57 and i<3: arms=.35+.6*abs(math.sin(t*5+i)); look=-.8
        if 72.1<t<78.2 and i<2: arms=.3+.45*abs(math.sin(b*pi/2)); rot=.1*math.sin(b*pi/2+0); oo=max(o,.2)
        # leaver acts
        if i==4 and 19.6<t<23.9: arms=0; oo=sing(t) if t>21.5 else o; look=.6 if t<21.4 else 0
        if i==0 and 88.4<t<97.3:
            seq=[(88.4,-1),(89.6,1),(90.9,-1),(92.0,1),(93.9,-1),(95.3,1),(96.4,0)]
            for a,v in seq:
                if t>a: look=v*ez((t-a)/.3)
            rot=.06*look
        # counting hop
        for li,n in CNT.items():
            if i<n:
                w=L[li][i][1]; u=(t-w)/.45
                if 0<u<1: y-=42*math.sin(pi*u); arms=max(arms,.8*math.sin(pi*u))
        if 84.8<t<85.5 and i==0: y-=60*math.sin(pi*(t-84.8)/.7)
        c.save(); c.translate(x,y); c.rotate(rot); penguin(c,t,i,oo,wave,arms,look,sh,feet)
        c.restore()
        if st=='leave':
            if i==4: fish(c,x-104,y-120,.6,t)
            if i==3: pillow(c,x-92,y-100,.7,.2)
        if st=='back' and i and t<101.8: ITEM(i,x,y-(395 if i!=1 else 400)-10*bob,back((t-98)/.4)*ez((101.8-t)/.4) if t>98 else 0)
    if 86.0<t: 
        out=1-ez((t-97.9)/1.5); dy=170*(1-out)
        if out>.01 and gx<2200: drift(c,365+gx,G+70+dy,420,190,'ffffff'); drift(c,365+gx,G+90+dy,400,150,'f7fbff'); drift(c,1565+gx,G+70+dy,420,190,'ffffff'); drift(c,1565+gx,G+90+dy,400,150,'f7fbff')
        if out>.01 and gx<2200: box(c,-300,G+58,2600,150,40,'f7fbff')
    # verse props
    fx=spot(5,4)
    q=show(19.75,24.0,t,.4)
    if q: fish(c,fx,G-440,q*.95,t)
    q=show(57.9,61.8,t,.4)
    if q: bubble(c,1570,250,q*.95,lambda:snowball(c,0,0,64+6*math.sin(t*4)))
    q=show(77.1,80.8,t,.4)
    if q: bubble(c,1330,250,q*.95,lambda:drum(c,0,10,.75,t,1))
    if 72.3<t<76.2:
        for k in range(8):
            u=(t*.4+k/8)%1; note(c,430+k*150+20*math.sin(t*2+k),520-360*u,1.1*math.sin(pi*u)*ez((t-72.3)/.5)*ez((76.2-t)/.5),CONF[k%5])
    # soft snowfall until the sun comes out, confetti at the end
    f=1-ez((t-39.5)/1.5)
    if f>0:
        for k in range(46): r=random.Random(k); y=(r.random()*1100+t*(50+40*r.random()))%1100-20; circ(c,(r.random()*2000+24*math.sin(t*.8+k)-X*.3)%2000-40,y,(4+6*r.random())*f,'ffffff')
    c.restore()
    # --- words & numbers
    if 21.55<t<23.9: q=show(21.55,23.9,t,.35); c.save(); c.translate(fx-330,300); c.scale(q+.001,q+.001); box(c,-240,-78,440,156,60,'ffffff'); c.move_to(170,40); c.line_to(262,70); c.line_to(170,-6); c.close_path(); col(c,'ffffff'); c.fill(); txt(c,'Uh-oh!',-20,0,104,'ff7a3d','ffffff',.05); c.restore()
    for li,n in ((1,5),(6,4),(11,3),(16,2),(20,1),(23,5)):
        l=L[li]; q=show(l[0][1]-.05,l[-1][2]+.35 if li!=16 else 76.2,t,.4)
        if li==23: q=show(l[0][1]-.05,106.7,t,.4)
        if q>.01: txt(c,str(n),960,(215 if li!=23 else 170),250,'ffffff',SC[n-1] if n!=2 else 'e59a00',.24,q,.03*math.sin(t*5))
    for li in (4,9,14,19):
        l=L[li]; e=(L[li+1][0][1]-.1) if li!=19 else 84.75; q=show(l[0][1],e,t,.35)
        if q>.01: txt(c,'?',960,250,260,'ffd84a','2f6fd0',.22,q,.12*math.sin(t*5))
    for li,n in CNT.items():
        e=L[li+1][0][1]-.35 if li!=24 else 113.2
        if li==15: e=71.35
        for i in range(n):
            w=L[li][i][1]; q=show(w-.03,e,t,.35)
            if q>.01: txt(c,str(i+1),spot(n,i)+SHIFT(t),262,200,'ffffff',SC[i] if i!=1 else 'e59a00',.26,q)
    q=show(84.8,87.0,t,.35)
    if q>.01: txt(c,'1',960,290,250,'ffffff',SC[0],.24,q)
    pop(c,t,94.05,'Hee hee!','ff8fb3',470,400,110,1.6); pop(c,t,95.5,'Boom!','f0433f',1450,400,120,.7); pop(c,t,96.05,'Boom!','f0433f',1480,330,130,.95)
    q=show(97.3,100.4,t,.4)
    if q>.01: txt(c,'Surprise!',960,150,190,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    def title(a,b2):
        q=show(a,b2,t,.6)
        if q>.01: txt(c,'Five Little',960,150,160,'ffffff','2f6fd0',.2,q,.015*math.sin(t*3)); txt(c,'Penguins',960,320,210,'ffd84a','2f6fd0',.2,q,-.015*math.sin(t*3))
    title(.8,7.1); title(9.7,13.9)
    q=show(7.3,9.6,t,.45)
    if q>.01: txt(c,'G9 Kids!',960,270,250,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    q=back((t-113.5)/.6) if t>113.5 else 0
    if q>.01: txt(c,'Bye bye!',960,170,200,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*4))
    q=back((t-114.2)/.6) if t>114.2 else 0
    if q>.01: txt(c,'G9 Kids',960,340,130,'ffffff','ff7a3d',.22,q)
    lyrics(c,t,L,until=113.4); logo_fade(c,t,DUR)
if __name__=='__main__': main(frame,sys.argv)
