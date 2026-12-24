from dinokit import *
DUR=110.0; G=850
L[1][0][1]=14.5
W0=lambda i,k:L[i][k][1]
CH=[(5,9),(14,18),(22,24)]
ST=[]   # every "stomp" that is sung
for l in L[1:]:
    for w in l:
        if FIX(w[0]).lower().strip(',!')=='stomp': ST.append(w[1])
EV=sorted(ST+[b for a,e in ((30.2,43.6),(62.3,75.0),(87.3,97.2)) for b in BE if a<b<e and min(abs(b-s) for s in ST)>.3 and not any(r-.5<b<r+.75 for r in (35.98,68.14,93.17))]+[b for b in BE if b<13.6 and b>8 or 43.6<b<46.4 or 103.2<b<107.6])
ROAR=[L[7][0],L[16][0],L[24][0]]
TURN=[(36.87,37.72),(69.11,69.96)]
def lift(t):
    """feet (left,right) heights: alternate feet land exactly on each stomp"""
    k=np.searchsorted(EV,t); out=[0,0]
    if k<len(EV):
        g=EV[k]-t; prev=EV[k-1] if k else -9; span=min(.44,EV[k]-prev)
        if g<span: u=1-g/span; out[k%2]=62*math.sin(pi*min(1,u**.8))**.8 if 0<u<1 else 0
    return tuple(out)
def hit(t):
    k=np.searchsorted(EV,t)-1; return math.exp(-(t-EV[k])*9) if k>=0 else 0
def roar(t):
    for r in ROAR:
        if r[1]-.08<t<r[2]+.05: return ez((t-r[1]+.08)/.12)*ez((r[2]+.05-t)/.15)
    return 0
def turn(t):
    for a,b in TURN:
        if a<t<b: return math.cos(2*pi*ez((t-a)/(b-a)))
    return 1
def lead(t): return sing(t)
def O(t): r=roar(t); return max(lead(t),2.3*r)
def crowd(c,t,spec,wave=False,arm=None,av=0,bow=0,small=1):
    """row of friends stomping together; spec: (kind,x,y,scale,extra)"""
    l=lift(t); h=hit(t); r=roar(t); sx=turn(t); o=O(t)
    for i,(k,x,y,s,ex) in enumerate(spec):
        a=arm or ('up' if r>.05 or t in () else 'down'); v=av or (.75*r if a=='up' else 0); rot=.05*(1 if l[0]>l[1] else -1)*max(l)/62-.04*r*0
        if arm is None and r<=.05: a,v='up',.32+.12*math.sin(beatph(t)*pi+i)
        kw=dict(l=l,arm=a,av=v,sx=sx,rot=rot,sq=h,bow=bow,ts=.9*math.sin(beatph(t)*pi/2+i*.4) if sx<0 else None)
        for q in (0,1):
            u=(t-EV[max(0,np.searchsorted(EV,t)-1)])/.45
            if q==(np.searchsorted(EV,t)-1)%2 and 0<=u<1 and t>EV[0] : puff(c,x+(q*2-1)*62*s,y+4,u,'ffffff',.8*s)
        if k in ('bear','duck'): pal(c,x,y,s,t,k,o,**kw)
        elif k in ('pink','lime','aqua'): baby(c,x,y,s,t,k,o,l=l,arm=v,rot=rot)
        else: dino(c,x,y,s,t,k,o,**kw,**ex)
# ------- places
def valley(c,t,px=0):
    vgrad(c,0,860,'7fd0ff','c9efff','fff6d8'); sun(c,250-px*.02,190,84,t)
    for k in range(5): cloud(c,(k*430+90-px*.05+t*9)%2300-180,150+(k*77)%130,.8+.13*(k%3),.95)
    for j,(x,h,w) in enumerate(((180,300,330),(620,420,420),(1180,350,400),(1650,440,430),(2100,300,360))):
        x-=px*.1; c.move_to(x-w,760); c.curve_to(x-w*.45,740,x-w*.32,760-h,x,760-h); c.curve_to(x+w*.32,760-h,x+w*.45,740,x+w,760); c.close_path(); col(c,('a9c8ee','b9b6ec')[j%2]); c.fill(); c.move_to(x-w*.17,760-h*.86); c.curve_to(x-w*.1,760-h*1.0,x+w*.1,760-h*1.0,x+w*.17,760-h*.86); c.curve_to(x+w*.08,760-h*.76,x+w*.02,760-h*.84,x-w*.05,760-h*.77); c.curve_to(x-w*.1,760-h*.74,x-w*.13,760-h*.8,x-w*.17,760-h*.86); col(c,'ffffff'); c.fill()
    # waterfall
    wx=905-px*.1; box(c,wx-34,470,68,290,20,'d8f4ff'); c.set_line_width(7); col(c,'a5defa'); [ (c.move_to(wx-18+j*18,490+((t*160+j*60)%200)),c.line_to(wx-18+j*18,530+((t*160+j*60)%200))) for j in range(3)]; c.stroke()
    hills(c,700,34,190,.6+px*.001,'a8df8a'); hills(c,748,24,150,2.2+px*.002,'8bd177')
    for j,x in enumerate((60,330,1500,1840)): palm(c,x-px*.35,790,.72+.1*(j%2),t,j)
    hills(c,800,8,260,1,'76c667')
def fore(c,t,h='4fae5a'):
    fern(c,30,1010,1.0,h,t,0); fern(c,1890,1010,1.0,h,t,2)
def lagoon(c,t):
    vgrad(c,0,640,'6fdcf0','bdf3ee','fff1c9'); sun(c,1330,180,78,t,'ffd85e','ffeaa0')
    for k in range(4): cloud(c,(k*560+t*8)%2300-150,110+(k*67)%120,.75+.15*(k%2),.95)
    for x,w,h in ((260,340,150),(1650,420,190)): ell(c,x,560,w,h,'8fd3a4'); ell(c,x+80,570,w*.8,h*.7,'7cc795')
    c.rectangle(-200,540,2400,200); col(c,'4fc6dc'); c.fill()
    for j in range(16):
        r=random.Random(j); y=560+130*r.random(); x=(r.random()*2100+t*(14+8*r.random()))%2100-60; limb(c,x,y,x+50+60*r.random(),y,6,'a9ecf2')
    c.move_to(-100,1300); c.line_to(-100,700); 
    for x in range(-100,2100,30): c.line_to(x,712+10*math.sin(x/140+t*.8))
    c.line_to(2100,1300); c.close_path(); col(c,'e9fbf7'); c.fill(); c.move_to(-100,1300)
    for x in range(-100,2100,30): c.line_to(x,728+10*math.sin(x/140+t*.8))
    c.line_to(2100,1300); c.close_path(); col(c,'ffe3a6'); c.fill(); hills(c,850,5,200,0,'fbd68f')
    palm(c,70,800,1.35,t,0); palm(c,1860,800,1.3,t,3)
    for x,y,h in ((420,955,'ff9fb8'),(1130,940,'ffffff'),(1480,960,'c5aaf2')): 
        for j in range(5): a=-pi+j*pi/4; ell(c,x+15*math.cos(a),y+15*math.sin(a),13,8,h,a)
def sunsetpark(c,t):
    vgrad(c,0,840,'ff9f8f','ffc38a','ffe9b0'); circ(c,960,600,250,'fff0b8'); circ(c,960,600,200,'ffe27a')
    for k in range(5): 
        x=(k*470+t*7)%2400-220; y=130+(k*71)%150; [circ(c,x+dx,y+dy,r,'ffe3d6') for dx,dy,r in ((-70,0,36),(-15,-22,50),(48,-8,40),(92,8,28))]; box(c,x-104,y-6,226,42,20,'ffe3d6')
    hills(c,690,40,210,.4,'d79ac0'); hills(c,742,26,160,2,'b9a3d6'); hills(c,798,8,260,1,'8fcf7a')
    for x,k in ((70,0),(1860,2)): palm(c,x,800,1.1,t,k,'4a9f78')
    # garland of leaves and flowers
    for j in range(17):
        x=j*120; y=24+34*math.sin(j*pi/4)**2; ell(c,x+60,y+4,44,14,'5bb15a',.25*(-1)**j); circ(c,x,y+12,20,('ff7f8f','ffffff','ffd84a','8fc7f7')[j%4]); circ(c,x,y+12,8,'fff3a8')
def grotto(c,t,day=0):
    vgrad(c,0,1000,mh('3b4a94','8fdcff',day),mh('5a6fc0','c9f1ff',day),mh('86a4dc','fff6d8',day)); 
    r=random.Random(4)
    if day<1:
        for j in range(50): x,y=1920*r.random(),560*r.random(); c.arc(x,y,2+2*r.random(),0,2*pi); c.set_source_rgba(1,1,.9,(1-day)*(.55+.25*math.sin(t*.9+j))); c.fill()
        circ(c,1500,210,86,'fff0b8') if day<=0 else circ(c,1500,210,86,mh('fff0b8','ffe27a',day))
    else: circ(c,1500,210,86,'ffe27a')
    if day>0: sun(c,1500,210,86,t,'ffe27a',mh('8fdcff','fff0b0',day))
    m=lambda a,b:mh(a,b,day)
    hills(c,680,40,210,.4,m('4f6ab0','a8df8a')); hills(c,750,26,150,2,m('46789f','8bd177'))
    for x,k in ((120,0),(390,1),(1560,2),(1830,3)): palm(c,x,800,1.0+.12*(k%2),t*.6,k,m('3a7f86','3fa863'))
    hills(c,800,8,260,1,m('4b9088','76c667'))
    if day<1:
        for j in range(8): a=(.5+.5*math.sin(t*1.2+j*1.9))*(1-day); x=150+j*230+40*math.sin(t*.4+j); y=430+90*math.sin(j*2.3+t*.5); c.arc(x,y,7,0,2*pi); c.set_source_rgba(1,.96,.6,.3+.6*a); c.fill()
    for x,s,h in ((230,.8,'ff9fb8'),(1690,.9,'8fc7f7')): shroom(c,x,846,s,h)
def nest(c,x,y,s,front):
    c.save(); c.translate(x,y); c.scale(s,s)
    if not front: ell(c,0,-52,230,60,'9a6a3c'); ell(c,0,-54,200,44,'c99a5c')
    else:
        c.move_to(-232,-56); c.curve_to(-200,-4,200,-4,232,-56); c.curve_to(214,50,120,66,0,66); c.curve_to(-120,66,-214,50,-232,-56); c.close_path(); col(c,'b98048'); c.fill(); r=random.Random(3); c.set_line_width(8); c.set_line_cap(C.LINE_CAP_ROUND)
        for j in range(26): a=-190+380*r.random(); b=-2+52*r.random()*(1-(a/210)**2); c.move_to(a-26,b+6*r.random()); c.line_to(a+26,b-8*r.random()); col(c,('d9a868','9a6a3c')[j%2]); c.stroke()
    c.restore()
def confetti(c,t,a,b,n=40):
    f=ez((t-a)/.8)*ez((b-t)/.8)
    if f<=0: return
    for k in range(n): r=random.Random(k+9); u=(r.random()+(t-a)*(.08+.05*r.random()))%1; c.save(); c.translate(1920*r.random()+40*math.sin(t*1.1+k),-30+930*u); c.rotate(t*1.2+k); ell(c,0,0,15*f+.1,8*f+.1,('ff7f8f','ffd84a','63c98a','62bdec','c5aaf2')[k%5]); c.restore()
def words(c,t):
    n=0
    XY=[(330,190),(960,150),(1470,200)]
    for i,s in enumerate(ST): pop(c,t,s,'Stomp!',('ff7a3d','37a35a','2f86d0')[i%3],*XY[i%3],150,.62)
    for r in ROAR:
        q=back((t-r[1])/.25)*ez((r[2]+.25-t)/.25) if r[1]<t<r[2]+.25 else 0
        if q>.01:
            for j in range(3): u=((t-r[1])*1.5+j/3)%1; c.new_sub_path(); c.arc(960,500,260+520*u,1.15*pi,1.85*pi); c.set_line_width(22*(1-u)+2); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff',.75*(1-u)*min(1,q)); c.stroke()
            txt(c,'Roar!',960,170,250,'ffd84a','ee5a3a',.2,q,.03*math.sin(t*14))
# ------- scenes
def s_intro(c,t):
    valley(c,t); fx=[(k,x,y,s,ex) for k,x,y,s,ex in ROW1]
    out=[]
    for i,(k,x,y,s,ex) in enumerate(ROW1):
        q=ez((t-.3-i*.28)/.9); x2=x+(1500 if x>960 else -1500)*(1-q); out.append((k,x2,y+12*0-abs(math.sin(t*8+i))*30*(0<q<1),s,ex))
    l=lift(t); crowd(c,t,out); fore(c,t)
ROW1=[('trike',300,G-6,.92,{}),('steg',1610,G-6,.92,{}),('rex',960,G,1.06,{}),('bear',630,G+36,1.18,{}),('duck',1290,G+36,1.18,{})]
ROW2=[('long',250,G-6,.86,{'neck':170}),('rex',1650,G,.96,{}),('trike',960,G+4,1.04,{}),('duck',620,G+36,1.18,{}),('bear',1300,G+36,1.18,{})]
ROW3=[('long',300,G-50,.82,{'neck':150}),('steg',1610,G-46,.88,{}),('trike',690,G-46,.84,{}),('rex',1240,G-44,.88,{}),('bear',500,G+42,1.08,{}),('duck',1430,G+42,1.08,{}),('pink',790,G+48,.92,{}),('aqua',965,G+58,1.0,{}),('lime',1140,G+48,.92,{})]
def s_reach(c,t):
    # one tall world: ground shot, up the long neck, then down to the feet
    up=ez((t-17.95)/2.0)*(1-ez((t-24.62)/1.15)); right=ez((t-17.75)/1.0)
    dn=ez((t-24.62)/1.15); camx=2100*right; camy=-1050*up+70*dn; z=1+.0*dn
    c.save(); c.translate(0,-camy)
    c.save(); c.translate(0,0); g=C.LinearGradient(0,-1300,0,840); [g.add_color_stop_rgb(p,*hx(h)) for p,h in ((0,'5fb8ff'),(.6,'8fd8ff'),(1,'fff6d8'))]; c.set_source(g); c.paint(); c.restore()
    sun(c,320,-880,90,t)
    for k in range(14): cloud(c,(k*397+t*10-camx*.12)%2400-220,-1080+(k*263)%1250,.8+.16*(k%3),.95)
    c.save(); c.translate(-camx*.3,0); hills(c,700,40,190,.6,'a8df8a',x1=3200); hills(c,752,24,150,2.2,'8bd177',x1=3200); [palm(c,x,800,.8,t,j) for j,x in enumerate((100,420,1500,1850,2300))]; c.restore()
    hills(c,800,8,260,1,'76c667'); c.translate(-camx,0)
    # A: stand up tall
    st=ez((t-14.4)/.9); rch=ez((t-16.2)/.5); cy=235+18*math.sin(t*1.5)
    if t<19.3:
        [fern(c,x,1010,.95,'4fae5a',t,j) for j,x in enumerate((40,1880))]
        for x,s in ((560,1.35),(960,1.75),(1360,1.35)): cloud(c,x,cy-60*(1-rch)-(40 if s>1.5 else -40),s*.8,1)
        stretch=1+.07*st+.05*rch
        c.save(); c.translate(960,G); c.scale(1,stretch); dino(c,0,0,.98,t,'rex',lead(t),arm='up',av=st); c.restore()
        for who_,x in (('bear',510),('duck',1410)):
            c.save(); c.translate(x,G+30); c.scale(1,stretch); pal(c,0,0,1.45,t,who_,lead(t),arm='sky',av=.35*st+.65*rch); c.restore()
        for j in range(10):
            r=random.Random(j); q=math.sin(pi*cl((t-16.4-.08*j)/1.1)); 
            if q>.02: K_star(c,360+j*133,330+60*r.random(),26*q)
    # B: long neck dino
    if t>17.6:
        X=2100+960; nk=1000; la=0
        if t>21.3: la=(-1)*ez((t-22.3)/.6)+2*ez((t-23.35)/.5)-1*ez((t-24.4)/.5)
        fs=lift2(t); [palm(c,2100+x,820,1.25,t,j) for j,x in enumerate((150,1780))]
        for j,x in enumerate((2100+470,2100+1460)):   # tall trees with friends in the top
            box(c,x-46,-560,92,1400,30,'a8744a'); [limb(c,x-10,-300+m*230,x+18,-300+m*230,8,'8c5d38') for m in range(5)]
        dino(c,X,G,1.12,t,'long',lead(t),l=fs,neck=nk,look=la,arm='down')
        for (w_,x) in (('bear',2100+470),('duck',2100+1460)):
            [circ(c,x+dx,-590+dy,r,h) for dx,dy,r,h in ((-130,40,96,'46a45c'),(130,40,96,'46a45c'),(0,30,120,'46a45c'))]
            pal(c,x,-560,1.25,t,w_,lead(t),arm='down',look=la); [circ(c,x+dx,-540+dy,r,h) for dx,dy,r,h in ((-150,20,80,'5cbb6a'),(-50,34,86,'67c676'),(60,34,86,'5cbb6a'),(156,20,80,'67c676'))]
        if t>24.6:
            for w_,x in (('bear',2100+440),('duck',2100+1480)): pal(c,x,G+36,1.35,t,w_,lead(t),l=fs)
            for e in (26.57,27.71):
                u=(t-e)/.6
                for x in (440,900,1040,1480): puff(c,2100+x,G+16,u,'ffffff',1.1)
                pop(c,t,e,'Down!' if e<27 else 'Ground!','37a35a',2100+960,300,150,1.0)
        for j,x in enumerate((2100+60,2100+1860)): fern(c,x,1050,1.0,'4fae5a',t,j)
    c.restore()
def lift2(t):
    if t<25.2: return (0,0)
    a=70*ez((t-25.3)/.5)*(1-ez((t-26.33)/.24)); b=70*ez((t-26.75)/.4)*(1-ez((t-27.47)/.24)); return (a,b)
def K_star(c,x,y,r,h='fff2a8'):
    c.move_to(x,y-r)
    for k in range(1,8): q=r*(.3 if k%2 else 1); an=-pi/2+k*pi/4; c.line_to(x+q*math.cos(an),y+q*math.sin(an))
    c.close_path(); col(c,h); c.fill()
def shake(c,t): h=hit(t); c.translate(0,5*h*math.sin(t*40))
def s_ch1(c,t): c.save(); shake(c,t); valley(c,t); crowd(c,t,ROW1); fore(c,t); c.restore()
def s_ch2(c,t):
    c.save(); shake(c,t); lagoon(c,t)
    n=sum(e<t for e in EV if e>60.5)
    for j in range(max(0,n-14),n):
        e=[e for e in EV if e>60.5][j]; a=min(1,(t-e)/.15)*ez((e+4.6-t)/1); r=random.Random(j); print3(c,180+1580*((j*.381)%1),915+36*(j%2),1.25,'d9a95c',a)
    crowd(c,t,ROW2); c.restore()
def s_tiny(c,t):
    # jungle glade: rex close up, then the nest
    z=ez((t-50.05)/1.0); 
    vgrad(c,0,900,'c9f5b8','eafbd0','fffbe0')
    for j in range(5): c.move_to(180+j*400,-40); c.line_to(300+j*400,-40); c.line_to(120+j*400,900); c.line_to(-90+j*400,900); c.close_path(); col(c,'ffffff',.28+.08*math.sin(t+j)); c.fill()
    for j in range(9): x=j*250-20; box(c,x-30,120,60,760,24,'b9d99a'); circ(c,x,100+30*(j%2),170,'a5d78c')
    hills(c,790,10,240,1,'8fd07a'); [fern(c,x,820,1.05,'62b96a',t,j) for j,x in enumerate((110,360,1580,1830))]
    [bloom(c,x,850,.9,h,t,j) for j,(x,h) in enumerate(((250,'ff9fc0'),(1690,'fff0a0')))]
    wig='wiggle' if t<50.0 or t>50.8 else 'down'
    c.save(); c.translate(960,830); s=1.42-.34*z; c.translate(0,-60*z); dino(c,0,0,s,t,'rex',lead(t),arm='wiggle',rot=.03*math.sin(t*7.5)); c.restore()
    for w_,x in (('bear',470),('duck',1450)): pal(c,x-(70 if x<960 else -70)*z,G+20,1.55-.2*z,t,w_,lead(t),arm='wiggle',rot=.04*math.sin(t*7.5+1))
    if t<50.6:
        for q in (-1,1):
            for m in range(3): u=(t*1.6+m/3)%1; a=ez((t-46.7)/.4)*ez((50.5-t)/.4); c.new_sub_path(); c.arc(960+q*270,500,30+40*u,-.6 if q>0 else pi-.6,.6 if q>0 else pi+.6); c.set_line_width(9); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff',(1-u)*a); c.stroke()
        for i in (3,4): pop(c,t,W0(10,i),'Wiggle!','ff7a3d',(380,1430)[i-3],210,120,.9)
    q=back((t-50.35)/.6)
    if t>50.35:
        nest(c,960,G+20+260*(1-min(1,q)),1.5,False)
        for j,(k,x) in enumerate((('pink',790),('aqua',960),('lime',1130))):
            g=abs(math.sin(t*9+j))*ez((t-51.2)/.4); qq=back((t-50.55-j*.15)/.5); baby(c,x,G+10+300*(1-min(1.03,qq))-14*g,1.05,t,k,max(lead(t),.7*g),arm=.4+.6*g,rot=.07*math.sin(t*9+j))
        nest(c,960,G+20+260*(1-min(1,q)),1.5,True)
    for s,x,y,w,h in ((52.12,620,250,'Hee hee!','f07fa6'),(52.91,1300,250,'Ha ha!','37a35a')): pop(c,t,s,w,h,x,y,120,1.0)
def s_tail(c,t):
    # flower field; tails swing left and right on the words
    vgrad(c,0,860,'a9e4ff','e3f7ff','fff4e0'); [cloud(c,(k*520+t*8)%2300-150,130+(k*61)%120,.9,.95) for k in range(4)]
    hills(c,680,40,230,2.4,'bfe6a0'); hills(c,745,24,170,.4,'a5da86'); hills(c,800,8,260,1,'8fd07a')
    ks=[(53.4,.0),(54.1,1),(54.77,-1),(55.54,1),(56.2,-1),(56.75,1),(57.5,0)]; v=0
    for (a,p),(b,q) in zip(ks,ks[1:]):
        if a<=t<b: v=p+(q-p)*ez((t-a)/(b-a)*1.15)
    for j in range(16):
        x=60+j*122; y=870+(j*37)%26; b=.35*v*(abs(x-960)<900); c.save(); c.translate(x,y); c.rotate(b*.5); bloom(c,0,0,.55,('ff9fc0','ffffff','ffd35a','c5aaf2')[j%4],t,j); c.restore()
    hp=.06*v
    for (w_,x,s) in (('bear',420,1.5),('duck',1500,1.5)):
        pal(c,x,G+30,s,t,w_,lead(t),ts=1.25*v,rot=-hp,arm='up',av=.25)
    dino(c,960,G+10,1.12,t,'steg',lead(t),ts=1.5*v,rot=-hp,arm='up',av=.3)
    for j in range(12): r=random.Random(j); u=((t-53.8)*.5+r.random())%1; x=960+(r.random()-.5)*1500+v*120*(1-u); ell(c,x,900-330*u,12*math.sin(pi*u)+.1,8*math.sin(pi*u)+.1,('ff9fc0','ffffff','ffd35a')[j%3],t*2+j)
    pop(c,t,55.54,'Side!','ff7a3d',1480,230,130,.6); pop(c,t,56.34,'Side!','2f86d0',420,230,130,.7)
def s_fly(c,t):
    vgrad(c,0,1080,'5fbcff','b9e8ff','f3fbff'); sun(c,300,190,90,t); X=(t-57)*420
    for k in range(9): r=random.Random(k); cloud(c,(k*330-X*(.35+.25*r.random()))%2500-250,120+680*r.random(),.7+.6*r.random(),.85)
    c.save(); c.translate(0,190); hills(c,770,46,230,X/900,'a8df8a'); hills(c,850,30,170,X/420,'8bd177')
    for k in range(6): palm(c,(k*430-X*.9)%2580-300,900,.6,t,k)
    c.restore()
    fl=[W0(13,0),W0(13,1),W0(13,2)]; k=np.searchsorted(fl,t)-1; f=.1
    if t<59.2: f=math.cos(pi*2*((t-fl[max(0,k)])/.45)) if k>=0 and t-fl[k]<.45 else .9
    else: f=.28+.08*math.sin(t*2.2)
    gl=ez((t-59.27)/.5); y=480+22*math.sin(t*2)-16*f; tilt=.07*gl*math.sin((t-59)*3)
    for m in range(6):
        u=(t*1.5+m/6)%1; yy=200+m*120; limb(c,2000-2300*u,yy,2000-2300*u+110,yy,7,'ffffff')
    ptero(c,960,y,1.02,t,f,lead(t),tilt)
    pal(c,275,y+350,1.25,t,'bear',lead(t),arm='flap',av=.5+.5*f,wings=True,rot=.05+tilt); pal(c,1645,y+340,1.25,t,'duck',lead(t),arm='flap',av=.5+.5*f,wings=True,rot=-.05+tilt)
    for i in (0,1,2)[:1]: pop(c,t,W0(13,0),'Flap, flap!','ff7a3d',900,140,115,1.5)
def s_shh(c,t):
    day=ez((t-84.9)/.7); grotto(c,t,day); wake=back((t-84.95)/.5) if t>84.95 else 0
    # tiptoe in small steps from the sides to the nest
    steps=[78.92,79.45,79.86,80.27,80.71,81.2,81.6,82.0]; p=0; ph=0
    for i,s in enumerate(steps): p+=ez((t-s)/.34)/8; ph=ph if t<s else i; 
    u=min([abs((t-s)/.34-.5) for s in steps]); hop=(1-min(1,u*2)); l=((60*hop,0) if ph%2 else (0,60*hop))
    lo=.5*lead(t)
    for w_,x0,x1,arm in (('bear',330,560,'shh'),('duck',1590,1360,'shh')):
        ar=arm if t<82.4 else ('up' if day>.3 else 'down'); pal(c,x0+(x1-x0)*p,G+30-10*hop-60*abs(math.sin((t-85)*6))*(t>85)*(t<85.6),1.4,t,w_,lo if t<84.6 else lead(t),l=l,arm=ar,av=day,look=(.6 if w_=='bear' else -.6)*(1-day),rot=.05*hop*(1 if ph%2 else -1))
    sl=t<84.98; br=.02*math.sin(t*1.7); nest(c,960,G+10,1.36,False)
    c.save(); c.translate(960,G+4-10-120*max(0,math.sin(pi*cl((t-84.98)/.5)))); c.scale(1+br,1-br); baby(c,0,0,1.5,t,'pink',0 if sl else max(.8,lead(t)),arm=wake,shut=sl,rot=.06*math.sin(t*.8) if sl else 0); c.restore()
    if day<1 : # leaf blanket
        yb=G-10+150*day; c.save(); c.translate(960,yb); [ell(c,q*78,0,120,44,'63b86c' if q else '6fc678',q*.12) for q in (-1,1,0)]; limb(c,-150,4,150,4,6,'4b9b58'); c.restore()
    nest(c,960,G+10,1.36,True)
    if sl:
        for m in range(3):
            v=(t*.3+m/3)%1; q=math.sin(pi*v)*ez((82.4-t)/.4 if t>81 else 1)
            if q>.03: txt(c,'z',1090+80*v+14*math.sin(v*5),500-170*v,56+36*v,'ffffff','5b6fd6',.22,q)
    q=show(75.25,76.5,t,.4,.3)
    if q>.01: txt(c,'Shh...',960,230,170,'ffffff','5b6fd6',.2,q)
    for i,(n,h,x) in enumerate((('1','ff7a3d',640),('2','37a35a',960),('3','2f86d0',1280))):
        s=W0(21,i); q=back((t-s)/.35)*ez((85.0-t)/.25) if s<t<85.0 else 0
        if q>.01: txt(c,n,x,250,260,'ffffff',h,.24,q)
    pop(c,t,84.95,'Wake up!','ff7a3d',960,215,200,1.0)
def s_final(c,t):
    c.save(); shake(c,t); sunsetpark(c,t); confetti(c,t,86,110)
    bow=0; arm=None; av=0
    if 94.3<t<97.3:
        bow=ez((t-94.5)/.35)*ez((97.0-t)/.5); fl=ez((t-95.1)/.35)*ez((97.0-t)/.5)
        arm='floor'; av=max(.01,fl); bow=.62*bow+.38*fl
    if t>=97.3: arm='wave'; av=.01
    if t>101.3 and t<103: arm='up'; av=.75
    c.save(); crowd(c,t,ROW3,arm=arm,av=av,bow=bow); c.restore(); c.restore()
SC=[(0,s_intro),(14.1,s_reach),(28.4,s_ch1),(46.45,s_tiny),(53.6,s_tail),(57.05,s_fly),(60.6,s_ch2),(74.95,s_shh),(85.72,s_final),(999,None)]
def frame(t,surf):
    c=C.Context(surf); c.set_source_rgb(1,1,1); c.paint()
    for i,(a,f) in enumerate(SC[:-1]):
        b=SC[i+1][0]
        if a<=t<b:
            d=.36
            if i and t<a+d: SC[i-1][1](c,t); c.push_group(); f(c,t); c.pop_group_to_source(); c.paint_with_alpha(ez((t-a)/d))
            else: f(c,t)
    words(c,t)
    def title(a,b):
        q=show(a,b,t,.6)
        if q>.01: txt(c,'Stomp Like a',900,105,140,'ffffff','2f86d0',.22,q,.012*math.sin(t*3)); txt(c,'DINOSAUR',900,255,195,'ffd84a','37a35a',.2,q,.012*math.sin(t*3+1))
    title(.5,5.2); title(7.4,14.0)
    q=show(5.45,7.35,t,.4)
    if q>.01: txt(c,'G9 Kids!',900,215,250,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    for i in (0,1): pop(c,t,W0(26,i),'Goodbye!',('ff7a3d','37a35a')[i],(560,1280)[i],210,150,1.5)
    q=back((t-103.2)/.6) if t>103.2 else 0
    if q>.01: txt(c,'Bye bye!',900,140,190,'ffd84a','2f6fd0',.2,q,.02*math.sin(t*4))
    q=back((t-104.9)/.5) if t>104.9 else 0
    if q>.01: txt(c,'G9 Kids!',900,310,150,'ffffff','ff7a3d',.22,q,.015*math.sin(t*5))
    lyrics(c,t,L,until=103.1); logo_fade(c,t,DUR)
if __name__=='__main__': main(frame,sys.argv)
