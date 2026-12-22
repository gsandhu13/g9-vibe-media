from kit import *
DUR=95.6
L[1][0][1]=10.05
# tail of the last line: aligner put "much fun" on the closing cheer; heard at 87.42 / 87.70
L[-1][-2][1:]=[87.42,87.64]; L[-1][-1][1:]=[87.70,88.2]
COLS=['f0433f','ff8f1f','ffd42e','4cb848','3f78e8','9a4fd0']
CALL=[]
for l in L:
    kid=False
    for w in l:
        if '(' in w[0]: kid=True
        CALL.append((w[1],w[2],kid))
        if ')' in w[0]: kid=False
def sing2(t,who):
    ver=any(a<=t<b for a,b in ((9.9,18.6),(37.7,46.4),(63.4,72.1)))
    for a,b,k in CALL:
        if a-.02<=t<=max(b,a+.18) and (not ver or who==2 or k==(who==1) ): return .35+.65*abs(math.sin((t-a)*11+.6))
    return 0
# ---- fruit, origin centre, about 100 px radius
def fface(c,t,seed,y,o,s=1):
    c.save(); c.translate(0,y); c.scale(s,s); face(c,t,seed,24,-8,9,o,'ff7f8f'); mouth(c,18,o,14); c.restore()
def leaf(c,x,y,rx,ry,rot,h='4cae4f'): ell(c,x,y,rx,ry,h,rot)
def strawberry(c,t=0,o=0,f=1):
    c.move_to(0,108); c.curve_to(-50,95,-112,10,-92,-45); c.curve_to(-75,-95,-25,-80,0,-66); c.curve_to(25,-80,75,-95,92,-45); c.curve_to(112,10,50,95,0,108); c.close_path(); col(c,COLS[0]); c.fill()
    for x,y in ((-62,-28),(62,-28),(-55,22),(55,22),(-26,64),(26,64),(0,84),(0,-42)): ell(c,x,y,4.5,8,'ffe08a')
    for a in (-1.15,-.6,0,.6,1.15): c.save(); c.translate(0,-70); c.rotate(a); ell(c,0,-4+20*abs(a),17,38,'45a84a',0) if 0 else (c.translate(0,-22),ell(c,0,0,16,34,'45a84a')); c.restore()
    limb(c,0,-84,6,-118,10,'3a8f40')
    if f: fface(c,t,1,2,o,1.05)
def orange(c,t=0,o=0,f=1):
    circ(c,0,0,100,COLS[1]); ell(c,-38,-48,26,16,'ffb765',-.7)
    if not f: pass
    limb(c,0,-92,4,-114,10,'7a5230'); leaf(c,36,-110,34,15,-.35)
    if f: fface(c,t,2,8,o,1.15)
def halforange(c,r=90):
    circ(c,0,0,r,COLS[1]); circ(c,0,0,r*.88,'fff1cf'); 
    for k in range(8):
        a=k*pi/4+.08; c.move_to(r*.08*math.cos(a+.35),r*.08*math.sin(a+.35)); c.arc(0,0,r*.8,a,a+.63); c.close_path(); col(c,'ffa53a'); c.fill()
def banana(c,t=0,o=0,f=1):
    c.move_to(-112,-58); c.curve_to(-95,60,20,120,112,40); c.curve_to(120,30,116,14,100,16); c.curve_to(30,22,-50,-10,-82,-78); c.curve_to(-92,-92,-114,-80,-112,-58); c.close_path(); col(c,COLS[2]); c.fill_preserve(); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(26); c.stroke()
    c.move_to(-104,-40); c.curve_to(-80,60,20,108,108,42); c.set_line_width(7); col(c,'f0b81c'); c.stroke()
    limb(c,-98,-90,-104,-112,20,'8a6a2c'); circ(c,116,28,11,'8a6a2c')
    if f: c.save(); c.translate(-6,14); c.rotate(.4); fface(c,t,3,0,o,.82); c.restore()
def pear(c,t=0,o=0,f=1,bite=0):
    c.move_to(0,-96); c.curve_to(58,-96,46,-30,74,4); c.curve_to(112,54,72,108,0,108); c.curve_to(-72,108,-112,54,-74,4); c.curve_to(-46,-30,-58,-96,0,-96); c.close_path(); col(c,COLS[3]); c.fill(); ell(c,-48,28,12,28,'8fdc7f',.25)
    limb(c,0,-92,8,-124,10,'7a5230'); leaf(c,40,-114,32,14,-.3,'2f8f3c')
    if bite:
        for x,y,r in ((76,-20,34),(88,22,32),(58,2,26)): circ(c,x,y,r,'fdf8dc')
    if f: fface(c,t,4,26,o,1.1)
def blueberry(c,t=0,o=0,f=1,r=100):
    s=r/100; c.save(); c.scale(s,s); circ(c,0,0,100,COLS[4]); ell(c,-40,-44,24,15,'8fb2f7',-.7)
    for k in range(5): a=-pi/2+k*2*pi/5; ell(c,18*math.cos(a),-78+9*math.sin(a),14,8,'27479f',a)
    circ(c,0,-78,8,'1d3a85')
    if f: fface(c,t,5,10,o,1.15)
    c.restore()
GR=[(-66,-34),(-22,-40),(22,-40),(66,-34),(-44,0),(0,-4),(44,0),(-24,36),(24,36),(0,72)]
def grapes(c,t=0,o=0,f=1):
    limb(c,0,-70,6,-112,10,'7a5230'); leaf(c,42,-88,36,22,-.2)
    for x,y in GR: circ(c,x,y,32,'7e37b4'); circ(c,x,y,29,COLS[5]); ell(c,x-10,y-12,8,5,'cfa3ee',-.6)
    if f: circ(c,0,0,46,COLS[5]); fface(c,t,6,2,o,.8)
def onegrape(c,x,y,r,a):
    circ(c,x,y,r,'7e37b4'); circ(c,x,y,r*.92,COLS[5]); ell(c,x+r*.45*math.cos(a),y+r*.45*math.sin(a),r*.22,r*.15,'e3c6f7',a)
FR=[strawberry,orange,banana,pear,lambda c,t=0,o=0,f=1:blueberry(c,t,o,f),lambda c,t=0,o=0,f=1:grapes(c,t,o,f)]
def put(c,fn,x,y,s,rot=0,*a):
    if s<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); fn(c,*a); c.restore()
# ---- extra friends (head + shoulders)
def cat(c,t,o,arms=0):
    F,D='f2a65a','d9823a'; box(c,-58,50,116,150,50,F); box(c,-58,74,116,44,14,'5cc36a')
    for s in (-1,1): c.move_to(s*66,-34); c.line_to(s*58,-104); c.line_to(s*12,-64); c.close_path(); col(c,F); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(12); c.stroke_preserve(); c.fill(); c.move_to(s*54,-52); c.line_to(s*52,-84); c.line_to(s*28,-62); c.close_path(); col(c,'ffc9dd'); c.fill()
    circ(c,0,0,70,F)
    for x in (-18,0,18): limb(c,x,-64,x*.8,-44,8,D)
    face(c,t,6,28,-8,9,o); ell(c,0,14,9,6,'e8628a'); mouth(c,30,o,13)
    for s in (-1,1):
        for k in (0,1): limb(c,s*46,20+k*12,s*82,14+k*18,4,'fff1df')
def lamb(c,t,o):
    F='fffaf0'; box(c,-60,50,120,150,54,F); box(c,-56,74,112,40,14,'ff8fb3')
    for k in range(11): a=k*2*pi/11; circ(c,64*math.cos(a),64*math.sin(a)-4,28,F)
    for s in (-1,1): ell(c,s*84,-6,26,14,'f3cdb0',s*.4)
    ell(c,0,6,56,58,'f9dcc4'); circ(c,-22,-54,22,F); circ(c,8,-60,25,F); circ(c,32,-50,18,F)
    face(c,t,7,24,-2,9,o); ell(c,0,20,9,6,'c98863'); mouth(c,34,o,13)
def hat(c,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    for dx,dy,r in ((-34,-44,30),(34,-44,30),(0,-62,36)): circ(c,dx,dy,r,'ffffff')
    c.rectangle(-42,-46,84,46); col(c,'ffffff'); c.fill(); box(c,-46,-14,92,24,10,'e3ecfa'); c.restore()
# ---- set
def rainbow(c,x,y,r0,w,a,frac=1):
    for k,h in enumerate(COLS): c.new_sub_path(); c.arc(x,y,r0-k*w,pi,pi+pi*frac); c.set_line_width(w+1); c.set_line_cap(C.LINE_CAP_BUTT); col(c,mh(h,'ffffff',.28),a); c.stroke()
def kitchen(c,t):
    col(c,'fff0cc'); c.paint()
    c.set_line_width(4); c.set_source_rgba(1,.82,.55,.35)
    for k in range(-3,24):
        c.move_to(k*96,-200); c.line_to(k*96,700)
    c.stroke()
    col(c,'9fe0d2'); c.rectangle(-200,500,2400,260); c.fill(); c.set_source_rgba(1,1,1,.6); c.set_line_width(5)
    for x in range(-160,2200,90): c.move_to(x,500); c.line_to(x,760)
    for y in (500,590,680): c.move_to(-200,y); c.line_to(2200,y)
    c.stroke()
    # round window with garden
    circ(c,170,250,168,'e39a5a'); c.save(); c.new_sub_path(); c.arc(170,250,146,0,2*pi); c.clip(); col(c,'8fdcff'); c.paint(); cloud(c,130+30*math.sin(t*.2),190,.6); ell(c,110,400,190,90,'8fd67c'); ell(c,280,420,170,100,'6fc465'); tree(c,230,350,.6,'4fb35a',2); c.restore()
    limb(c,170,106,170,394,12,'e39a5a'); limb(c,26,250,314,250,12,'e39a5a')
    # shelf and hanging utensils on the right
    box(c,1490,232,430,20,8,'e39a5a')
    for k,h in enumerate(('ff8fb3','6fc3f0')): box(c,1520+k*100,150,74,82,14,h); box(c,1514+k*100,134,86,24,8,'ffffff')
    limb(c,1500,300,1900,300,10,'b98048')
    # bunting
    for k in range(9):
        x=360+k*135; y=26+20*math.sin((k+.5)/9*pi); c.move_to(x-45,y-6); c.line_to(x+45,y-6); c.line_to(x,y+58); c.close_path(); col(c,COLS[k%6]); c.fill()
def counter(c):
    col(c,'f3b774'); c.rectangle(-300,690,2600,120); c.fill(); col(c,'ffd199'); c.rectangle(-300,690,2600,16); c.fill()
    col(c,'d98f4e'); c.rectangle(-300,806,2600,16); c.fill(); col(c,'5bb8c9'); c.rectangle(-300,822,2600,500); c.fill()
    for x in range(-200,2300,320): rr(c,x,856,290,300,24); col(c,'7accd8'); c.fill()
def splat(c,x,y,r,h,t):
    for k in range(9): a=k*2*pi/9+.3; circ(c,x+r*.82*math.cos(a),y+r*.82*math.sin(a),r*(.26+.05*math.sin(k*2.1)+.012*math.sin(t*2+k)),h)
    circ(c,x,y,r*.9,h)
def star(c,x,y,r,h='ffffff',a=1):
    c.move_to(x,y-r)
    for k in range(1,8): q=r*(.28 if k%2 else 1); an=-pi/2+k*pi/4; c.line_to(x+q*math.cos(an),y+q*math.sin(an))
    c.close_path(); col(c,h,a); c.fill()
# arcs of little fruit on the plate
ARC=[]
for k in range(6):
    r=268-k*43; n=max(3,int(pi*r/47)); 
    for j in range(n): a=pi+pi*(j+.5)/n; ARC.append((k,j/n,r*math.cos(a),r*math.sin(a)))
def plate(c,t,x,y,s,appear,boost):
    if s<=.01: return
    c.save(); c.translate(x,y); c.scale(s,s); circ(c,0,0,335,'6fa8ee'); circ(c,0,0,318,'ffffff'); circ(c,0,0,296,'eef4fd'); c.translate(0,95)
    for k,h in enumerate(COLS): c.new_sub_path(); c.arc(0,0,268-k*43,pi,2*pi); c.set_line_width(44); c.set_line_cap(C.LINE_CAP_BUTT); col(c,h,.30); c.stroke()
    for k,f,px,py in ARC:
        q=back(cl((t-appear[k]-f*.45)/.35)) if t>appear[k] else 0
        if q>.02: b=1+.3*boost(k,f); put(c,FR[k],px,py*1.0,.225*q*b,0,t,0,0)
    for sx in (-1,1): cloud(c,sx*190-8,18,.95)
    c.restore()
VERS=[(9.7,14.1,0,'RED'),(14.1,18.7,1,'ORANGE'),(37.6,41.95,2,'YELLOW'),(41.95,46.5,3,'GREEN'),(63.3,67.6,4,'BLUE'),(67.6,72.2,5,'PURPLE')]
ANS=[11.9,16.45,40.0,44.3,65.55,69.72]
CW=[[],[],[],[],[],[]]    # when each colour is named in the choruses
for l in L[1:]:
    ws=[FIX(w[0]).strip(',!?').lower() for w in l]
    if ws[0]=='red':
        for k,n in enumerate(('red','orange','yellow','green')): CW[k].append(l[ws.index(n)][1])
YUM=[w[1] for l in L[1:] for w in l if w[0].lower().startswith('yum')]
CAM=[(0,960,540,1),(9.6,960,540,1),(10.6,960,500,1.09),(18.4,960,500,1.09),(19.2,960,540,1),(31.4,960,540,1),(32.4,960,480,1.1),(35,960,480,1.1),(37.4,960,540,1),(38.4,960,500,1.09),(46.2,960,500,1.09),(47,960,540,1),(59.2,960,540,1),(60.2,960,480,1.1),(62.4,960,480,1.1),(63.3,960,540,1),(64.2,960,500,1.09),(71.8,960,500,1.09),(72.6,960,540,1),(96,960,540,1)]
def frame(t,surf):
    c=C.Context(surf); cx,cy,z=camera(CAM,t); c.save(); c.translate(W/2,H/2); c.scale(z,z); c.translate(-cx,-cy); p=pulse(t); bp=beatph(t)
    o1,o2,oa=sing2(t,0),sing2(t,1),sing2(t,2)
    kitchen(c,t)
    chor=18.7<t<37.6 or 46.4<t<63.3 or 72.2<t<88.4
    # wall rainbow
    for a,b in ((31.6,37.4),(59.4,63.2),(84.4,97)):
        if a<t<b: rainbow(c,960,700,800,34,ez((b-t)/.5) if b<90 else 1,ez((t-a)/1.4))
    # sparkles
    for a,b in ((31.6,37.3),(59.4,63.1),(74.2,80),(84.4,96)):
        f=ez((t-a)/.4)*ez((b-t)/.4)
        if f>0:
            for m in range(14): r=random.Random(m); g=(t*.4+r.random())%1; star(c,130+1660*r.random(),90+520*r.random(),30*math.sin(pi*g)*f+.1,'ffffff' if m%2 else 'fff2a8')
    # title-time marching fruit handled below; characters
    bob=lambda s:9*math.sin(bp*pi+s)
    fin=ez((t-80.2)/.8)
    bx,dx=360-90*fin,1560+80*fin
    joy=(chor and not 80.2<t<84.4) or t>88.4 or t<9
    for fn,x,sd,o in ((bear,bx,0,o1 if not chor else oa),(duck,dx,1,o2 if not chor else oa)):
        wave=1 if t>88.6 and sd==0 or t>88.6 else 0
        c.save(); c.translate(x,432+bob(sd*pi/2)); c.rotate(.045*math.sin(bp*pi+sd)); c.scale(1.6,1.6); hold=(sd==0 and 44.2<t<46.4)
        fn(c,t,o,False,wave,0 if wave or hold or (not joy) else .4+.8*p); hat(c,0,-62,.95 if sd==0 else .9,0); 
        c.restore()
    if t>80.3:
        for i,(fn,x) in enumerate(((lambda c,t,o:(bunny_body(c),bunny(c,t,o)),620),(cat,960),(lamb,1300))):
            q=back((t-80.5-i*.35)/.6) if t>80.5+i*.35 else 0
            if q>0: c.save(); c.translate(x,560+260*(1-q)+bob(i*1.3)); c.rotate(.04*math.sin(bp*pi+i)); c.scale(1.25,1.25); fn(c,t,oa); c.restore()
    # plate
    for a,b,ap in ((18.7,37.0,None),(46.4,62.9,46.9),(72.2,88.4,72.6)):
        if a<t<b:
            appear=[CW[k][0] if k<4 else 999 for k in range(6)] if ap is None else [ap+k*.25 if (k<4 or a>70) else 999 for k in range(6)]
            def boost(k,f):
                v=0
                for w in CW[k]:
                    if 0<t-w<1: v=max(v,math.exp(-((t-w-f*.45)/.16)**2))
                if a>70 and 74.2<t<76.2: v=max(v,math.exp(-((t-74.3-k*.22)/.2)**2))
                return v
            q=back((t-a)/.6)*ez((b-t)/.4); yy=430+620*(1-min(1.05,q)); s=1
            if a>70: s=1-.48*fin; yy=yy-205*fin
            plate(c,t,960,yy,s,appear,boost)
    # verse stage
    for (a,b,k,name),an in zip(VERS,ANS):
        if a<t<b:
            q=back((t-a)/.45)*ez((b-t)/.25); 
            if q<=.01: continue
            c.save(); c.translate(960,440); c.scale(q,q); splat(c,0,0,285,mh(COLS[k],'ffffff',.32),t); c.restore()
            r=ez((an+.15-t)/.25)
            if r>.01: txt(c,'?',960,455+8*math.sin(t*5),330*r+1,'ffffff',COLS[k],.16,q,.08*math.sin(t*4))
            nm=[w[1] for l in L[1:] for w in l if FIX(w[0]).strip('?!,').lower()==name.lower() and a<w[1]<b][:1]
            if nm and t>nm[0]: txt(c,name,960,150,135,COLS[k] if k!=2 else 'ffc400','ffffff',.24,max(.01,back((t-nm[0])/.35)*ez((b-t)/.25)))
            if nm and 0: pass
    counter(c)
    e=back((t-0)/1) 
    def stage(k): a,b,_,_=VERS[k]; an=ANS[k]; return (max(0,back((t-an)/.4))*ez((b-t)/.25) if an<t<b else 0),an
    # red
    q,an=stage(0)
    if q>0:
        s2=back((t-12.6)/.5) if t>12.6 else 0
        if s2>0:
            c.save(); c.translate(960,742); c.scale(s2*ez((14.1-t)/.25)+.001,s2*ez((14.1-t)/.25)+.001); ell(c,0,26,270,34,'ffffff'); ell(c,0,20,240,26,'dfe9f8'); box(c,-190,-46,380,64,26,'c98a4b'); box(c,-178,-52,356,40,20,'f8dfb0'); c.restore()
        k=ez((t-13.25)/.42); y=430+ (590-430)*k-70*math.sin(pi*k); sq=.12*math.exp(-max(0,t-13.67)*7)*(t>13.67)
        c.save(); c.translate(960,y); c.scale(1.45*q*(1+sq),1.45*q*(1-sq)); strawberry(c,t,oa); c.restore()
    q,an=stage(1)
    if q>0:
        for m in range(12):
            a=m*pi/6+t*.4; r=back((t-16.65)/.5) if t>16.65 else 0
            if r>0: limb(c,960+185*math.cos(a),470+185*math.sin(a),960+(185+62*r)*math.cos(a),470+(185+62*r)*math.sin(a),20*q,'ffd42e')
        if t>17.84:
            r=back((t-17.84)/.35)*ez((18.7-t)/.25)
            for sx in (-1,1): c.save(); c.translate(960+sx*300*min(1,r),660); c.rotate(sx*.2); c.scale(max(.01,r),max(.01,r)); halforange(c); c.restore()
        put(c,orange,960,470,1.55*q*(1+.03*math.sin(t*20)*(17.2<t<17.8)),.05*math.sin(t*5),t,oa)
        if t>17.28:
            for m in range(10):
                g=(t-17.28-m*.03)/.95
                if 0<g<1: a=-pi*(m+.5)/10; x=960+(130+210*g)*math.cos(a); y=440+(130+170*g)*math.sin(a)+260*g*g; ell(c,x,y,13*(1-.5*g),19*(1-.5*g),'ffb23e')
    q,an=stage(2)
    if q>0:
        s2=back((t-40.8)/.4)*ez((41.95-t)/.25) if t>40.8 else 0
        if s2>0: c.save(); c.translate(960,716); c.scale(s2,s2); box(c,-250,-58,500,110,52,'ff8fb3'); box(c,-222,-46,444,50,25,'ffb3cc'); [circ(c,sx*250,-2,20,'ffd84a') for sx in (-1,1)]; c.restore()
        put(c,banana,960,470+80*ez((t-40.85)/.4),1.6*q,.13*math.sin((t-40)*3.2),t,oa)
        for m in range(4):
            g=(t-41-m*.15)/.9
            if 0<g<1: x=700+m*175; heart(c,x+(0 if m in(0,3) else 0),360-110*g if m in (0,3) else 250-60*g,26*math.sin(pi*g),'ff7fa8')
    q,an=stage(3)
    if q>0: put(c,pear,960,480,1.6*q,.05*math.sin(t*6),t,oa)
    if 44.2<t<46.5:
        r=back((t-44.2)/.3)*ez((46.5-t)/.25); bt=t>44.55; hx0,hy=bx+92,470+(20 if not bt else 6*math.sin(t*22)*math.exp(-(t-44.55)*3))
        arm(c,bx+88,600,hx0+26,hy+50,'b9744a',46); c.save(); c.translate(hx0+20,hy+10); c.scale(-.62*r,.62*r); pear(c,t,0,0,bt); c.restore(); circ(c,hx0+34,hy+62,26,'b9744a')
        if bt:
            for m in range(8):
                g=(t-44.55)/.8; a=m*pi/4+.3
                if g<1: circ(c,hx0-10+110*g*math.cos(a),hy+90*g*math.sin(a)+120*g*g,9*(1-g)+2,'fdf8dc' if m%2 else COLS[3])
    pop(c,t,44.52,'Crunch!','4cb848',430,215,110,1.3)
    q,an=stage(4)
    if q>0:
        ell(c,960,770,215*q,22,'d98f4e')
        for m in range(9): xx=960+(m-4)*36; circ(c,xx,642-14*(m%2)-10*math.sin(m*pi/8),30*q,COLS[4] if m%2 else '2f62c8')
        c.save(); c.translate(960,700); c.scale(q,q); c.move_to(-210,-50); c.line_to(210,-50); c.curve_to(200,30,120,66,70,66); c.line_to(-70,66); c.curve_to(-120,66,-200,30,-210,-50); c.close_path(); col(c,'ffffff'); c.fill(); box(c,-216,-62,432,24,12,'ff8fb3'); c.restore()
        put(c,blueberry,960,440,1.35*q,.04*math.sin(t*5),t,oa)
        for t0,tx,n in ((66.7,bx+110,0),(67.12,dx-110,1)):
            g=cl((t-t0)/.42)
            if g>0: x=960+(tx-960)*g; y=610+(655-610)*g-240*math.sin(pi*g); blueberry_at(c,x,y,44*q)
    q,an=stage(5)
    if q>0:
        RX,RY=400,62; pr=ez((t-70.05)/.3); c.save(); c.translate(960,742); c.scale(RX,RY); c.arc(0,0,1,0,2*pi); c.restore(); c.set_dash([4,30]); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(9); col(c,'ffffff',.9*pr); c.stroke(); c.set_dash([])
        its=[(m*pi/4+(t-70)*2.6) for m in range(8)]
        for a in sorted(its,key=lambda a:math.sin(a)):
            if math.sin(a)<0: onegrape(c,960+RX*math.cos(a),742+RY*math.sin(a)-32,38*q*pr+.1,a*5)
        put(c,grapes,960,455,1.75*q,.05*math.sin(t*5),t,oa)
        for a in sorted(its,key=lambda a:math.sin(a)):
            if math.sin(a)>=0: onegrape(c,960+RX*math.cos(a),742+RY*math.sin(a)-32,42*q*pr+.1,a*5)
    # intro: fruit friends roll in and line up; chorus 2 and end: they dance on the counter
    def line(a,b,rol):
        for k in range(6):
            u=(t-a-k*.28)/1.1; q=ez((b-t-(5-k)*.0)/.4)
            if u<=0 or q<=.01: continue
            tx=960+(k-2.5)*190; x=tx-1500*(1-ez(u)) if rol else tx; hp=abs(math.sin(bp*pi+(k%2)*pi/2))*30*(u>=1); s=.62*q*(1 if rol else back(u*2.2))
            r=-(1-ez(u))*9 if rol else .08*math.sin(bp*pi+k); put(c,FR[k],x,728-hp,s,r,t,oa if t>18 else (.6*abs(math.sin(t*9)) if 3.3<t<5 else 0))
    if t<9.7: line(.2,9.7,True)
    if 46.4<t<63.2 : line(46.7,63.1,False)
    if t>84.2: line(84.3,97,False)
    # everyone gets a bite
    if 80<t<84.6:
        for i,(tx,ty,k) in enumerate(((bx+120,650,0),(620,745,1),(960,745,3),(1300,745,4),(dx-120,650,2))):
            t0=81.5+i*.26; g=cl((t-t0)/.55); 
            if t>t0: x=960+(tx-960)*g; y=330+(ty-330)*g-190*math.sin(pi*g); put(c,FR[k],x,y,.46*ez((84.5-t)/.3)*ez((t-t0)/.15),.1*math.sin(t*5+i),t,0,0)
    c.restore()
    # words
    for i,w in enumerate(YUM):
        n=i%6; pop(c,t,w,'Yum!',COLS[(0,1,3,4,5,0)[n]],(330,960,1440)[n%3],(150,110,170)[n%3],140,.75)
    for k in range(4):
        for w in CW[k]: pop(c,t,w,('Red!','Orange!','Yellow!','Green!')[k],COLS[k] if k!=2 else 'e0a400',(330,1440,330,1440)[k],(160,170,160,170)[k],130,1.0)
    def title(a,b):
        q=show(a,b,t,.6)
        if q>.01:
            word='Rainbow'; z=190; wd=[twidth(c,h,z) for h in word]; x=960-sum(wd)*q/2
            for j,(h,w) in enumerate(zip(word,wd)): txt(c,h,x+w*q/2,215+12*math.sin(t*4-j*.6),z,(COLS+['f0433f'])[j],'ffffff',.24,q); x+=w*q
            txt(c,'Fruit Song',960,410,170,'ffffff','2f6fd0',.2,q,.02*math.sin(t*4))
    title(.5,3.2); title(5.9,9.6)
    q=show(3.34,5.8,t,.45)
    if q>.01: txt(c,'G9 Kids!',960,320,250,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    q=back((t-88.7)/.6) if t>88.7 else 0
    if q>.01: txt(c,'Bye bye!',960,170,200,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*4))
    q=back((t-91.76)/.45) if t>91.76 else 0
    if q>.01: txt(c,'G9 Kids!',960,360,170,'ffffff','ff7a3d',.22,q,.02*math.sin(t*6))
    lyrics(c,t,L,until=88.7,col2='7dffb0'); logo_fade(c,t,DUR)
def heart(c,x,y,r,h):
    if r<1: return
    c.move_to(x,y+r); c.curve_to(x-r*1.6,y-r*.2,x-r*.7,y-r*1.2,x,y-r*.35); c.curve_to(x+r*.7,y-r*1.2,x+r*1.6,y-r*.2,x,y+r); col(c,h); c.fill()
def blueberry_at(c,x,y,r): c.save(); c.translate(x,y); blueberry(c,0,0,0,r); c.restore()
def bunny_body(c): box(c,-56,50,112,150,48,'c9b6f2'); box(c,-56,74,112,42,14,'ffd84a')
if __name__=='__main__': main(frame,sys.argv)
