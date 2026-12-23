from farmkit import *
DUR=110.0; G=770
L[1][0][1]=11.1; L[0]=[['G',3.01,3.45],['Nine',3.48,4.05],['Kids!',4.08,4.93]]
bp=lambda t:beatph(t)/2
CH=[(4,5,8),(10,5,8),(12,5,8),(18,5,8),(20,5,8)]          # animal-sound words (line, first, last)
SND=[(L[l][a][1],L[l][b-1][2]) for l,a,b in CH]
SAY={4:(4,'Moo!','a8673a'),10:(10,'Oink!','ee5f86'),12:(12,'Baa!','6f7588'),18:(18,'Quack!','ff8a1f'),20:(20,'Neigh!','8f5a34')}
def an(k,t):       # singing amount of animal k (0 cow 1 pig 2 sheep 3 duck 4 horse)
    a,b=SND[k]
    if a-.05<t<b+.1: return sing(t)
    w=L[21][k]
    return sing(t) if w[1]-.03<t<w[2]+.1 else 0
def isanimal(t): return any(a-.05<t<b+.1 for a,b in SND) or 95.7<t<98.6
def allsing(t): return 28<t<43.6 or 61.7<t<77.4 or 99.7<t<103
lead=lambda t:0 if isanimal(t) else sing(t)
PAN=[(0,0),(27.45,0),(28.9,2100),(43.5,2100),(44.95,4200),(52.95,4200),(54.25,6300),(61.35,6300),(62.8,8400),(63.4,8480),(76.8,11000),(77.3,11060),(78.7,13200),(86.75,13200),(88.1,15300),(95.25,15300),(96.35,17400),(300,17400)]
S=dict(barn=0,mill=2100,pig=4200,sheep=6300,ride=8400,pond=13200,horse=15300,yard=17400)
LIN={(63.4,76.8)}
def pan(t):
    for (a,x),(b,y) in zip(PAN,PAN[1:]):
        if a<=t<=b:
            k=(t-a)/(b-a); return x+(y-x)*(k if (a,b) in LIN else ez(k))
    return PAN[-1][1]
SUNX=330
def world(c,t,X):
    d=ez((t-10.9)/2.4)
    g=C.LinearGradient(0,0,0,760)
    for p,a,b in ((0,'8a8fd8','58b8f8'),(.55,'f7b7b0','a9defc'),(1,'ffd9a0','e6f7ff')): g.add_color_stop_rgb(p,*mix(a,b,d))
    c.set_source(g); c.paint()
    if d<1:
        for k in range(26): r=random.Random(k+3); circ(c,1900*r.random(),330*r.random(),3); c.set_source_rgba(1,1,1,(1-d)*(.4+.3*math.sin(t*1.3+k))); c.fill()
    for k in range(5): cloud(c,(k*470+700-X*.05-t*6)%2500-250,110+(k*83)%160,.8+.12*(k%3),.75+.2*d)
    # sun: peeks before the song starts, pops up on "sun"
    u=ez((t-11.3)/1.5); y=640-430*(back(u) if u<1 else 1)-0*t; y+= -34*ez((t-7)/3)*(1-u); sx=SUNX
    c.save(); c.translate(sx,y); 
    g=C.RadialGradient(0,0,60,0,0,330); g.add_color_stop_rgba(0,1,.9,.5,.55); g.add_color_stop_rgba(1,1,.9,.5,0); c.set_source(g); c.arc(0,0,330,0,2*pi); c.fill()
    c.save(); c.rotate(t*.18)
    for k in range(12): c.save(); c.rotate(k*pi/6); c.move_to(-17,-116); c.line_to(17,-116); c.line_to(0,-160); c.close_path(); col(c,'ffd23f'); c.fill(); c.restore()
    c.restore(); circ(c,0,0,102,'ffd84a'); SHUT[0]=False; face(c,t,4,33,-8,11,0,'ffab5c'); SHUT[0]=False; mouth(c,26,(sing(t) if allsing(t) else 0),22); c.restore()
    dk=lambda h:mh(mh(h,'5a5f9a',.34),h,d)
    for par,base,w,am,h1 in ((.12,600,520,120,'a8dcae'),(.24,650,420,100,'8fd08e')):
        c.move_to(-60,900)
        for x in range(-60,2000,30): q=(x+X*par); c.line_to(x,base-am*(.5+.5*math.sin(q/w*2.4))-26*math.sin(q/170))
        c.line_to(2000,900); c.close_path(); col(c,dk(h1)); c.fill()
    # crop fields
    off=X*.42
    for i in range(int(off//560)-1,int(off//560)+6):
        x=i*560-off; h=('f3d36b','b5dd6c','e9b95f','9ed66f')[i%4]
        c.move_to(x,900); c.curve_to(x+80,620,x+480,620,x+600,900); c.close_path(); col(c,dk(h)); c.fill_preserve(); c.save(); c.clip(); c.set_line_width(7); col(c,dk(mh(h,'7a8a3a',.25)))
        for k in range(7): c.move_to(x+300,560); c.line_to(x-60+k*120,920)
        c.stroke(); c.restore()
    for i in range(int(X*.6//430)-1,int(X*.6//430)+7):
        r=random.Random(i*13); x=i*430-X*.6+150*r.random()
        if r.random()<.7 and not 9850<i*430<10660 and not 11700<i*430<12480: tree(c,x,735,.72+.3*r.random(),dk(('5fb765','4faa62','74c26a')[i%3]),0)
    c.move_to(-60,1200)
    for x in range(-60,2000,30): c.line_to(x,G-38+9*math.sin((x+X)/230))
    c.line_to(2000,1200); c.close_path(); col(c,dk('7ccc62')); c.fill()
    c.move_to(-60,1200)
    for x in range(-60,2000,30): c.line_to(x,G+92+8*math.sin((x+X)/300+1))
    c.line_to(2000,1200); c.close_path(); col(c,dk('6abb55')); c.fill()
    for i in range(int(X//170)-1,int(X//170)+13):
        r=random.Random(i*7+1); x=i*170-X+90*r.random(); y=G+118+42*r.random()
        if r.random()<.5: flower(c,x,y,('ffffff','ffb3cf','ffe27a','c9a7f2')[i%4],.75)
        else: [limb(c,x+q*9,y,x+q*15,y-20,5,dk('4fa048')) for q in (-1,0,1)]
def at(c,x,y,s,f,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); f(); c.restore()
def waves(c,x,y,t,s,e,h='ffffff',dr=1):
    f=ez((t-s)/.3)*ez((e-t)/.4)
    if f<=0: return
    for k in range(3):
        u=(t*.8+k/3)%1; c.new_sub_path(); a0=-.5 if dr>0 else pi-.5; c.arc(x,y,60+170*u,a0,a0+1.0); c.set_line_width(13); c.set_line_cap(C.LINE_CAP_ROUND); col(c,h,f*math.sin(pi*u)); c.stroke()
def note(c,x,y,s,h):
    if s>.02: c.save(); c.translate(x,y); c.scale(s,s); ell(c,0,0,22,16,h,-.4); limb(c,18,-4,18,-76,8,h); limb(c,18,-76,46,-58,11,h); c.restore()
NC=['f0433f','ff9d2e','2f7bea','9a4fd0','2fa35a']
def says(c,t,li,x,y):
    """three big sound words, one per sung word"""
    l=L[li]; _,w,h=SAY[li]
    for j in range(3):
        s0=l[5+j-(len(l)==7)*0][1] if len(l)>5+j else 0
    ws=l[-3:]
    q0=335 if len(w)>5 else 255
    for j,wd in enumerate(ws):
        e=ws[-1][2]+.45; q=show(wd[1]-.03,e,t,.28,.25)
        px,py=[(x-q0,y+66),(x,y-24),(x+q0,y+66)][j]
        if q>.01: txt(c,w,px,py,118,'ffffff',h,.26,q,(j-1)*.09+.03*math.sin(t*6+j))
def label(c,t,w,s,e,x,y,h):
    q=show(s,e,t,.35)
    if q>.01: box(c,x-150*q,y-62*q,300*q,124*q,34*q+.1,'ffffff'); txt(c,w,x,y+4,92,h,'ffffff',.05,q)
hop=lambda t,a=16:a*abs(math.sin(bp(t)*pi))
def chorus_words(c,t,b,bx,by):
    l=L[b]; pop(c,t,l[0][1],'Hello!','2f7bea',bx-60,by,120,1.0); pop(c,t,l[1][1]+.02,'Hello!','ff7a3d',bx+330,by+30,120,1.1)
    a=L[b+1][0][1]; q=show(a,a+3.6,t,.4)
    if q>.01: txt(c,'?',bx+330,by+40,230,'ffd84a','2f6fd0',.22,q,.12*math.sin(t*4))
def frame(t,surf):
    c=C.Context(surf); X=pan(t); o=lead(t); al=sing(t) if allsing(t) else 0; world(c,t,X); vis=lambda n,w=2300:-700<S[n]-X<w
    pk=any(a<t<b for a,b in ((27.45,28.9),(43.5,44.95),(52.95,54.25),(61.35,62.8),(77.3,78.7),(86.75,88.1),(95.25,96.35)))
    # ---------- 1 barnyard at sunrise
    if vis('barn'):
        x0=S['barn']-X; op=.24*ez((t-15.7)/.7)*(1-ez((t-19.2)/.3))+.92*ez((t-19.3)/.8)
        def peek(c):
            if t<19.4:
                for ex,ey,k in ((-26,-120,1),(24,-190,2),(14,-62,3)):
                    q=ez((t-15.9-.25*k)/.3); bl=((t+k*.9)%1.9)<.13
                    for s in (-1,1):
                        if bl: limb(c,ex+s*15-7,ey,ex+s*15+7,ey,4,'ffffff')
                        else: circ(c,ex+s*15,ey,10*q+.1,'ffffff'); circ(c,ex+s*15,ey,5.5*q+.1,'2b2140')
        barn(c,x0+1330,G-10,1.12,op,peek)
        h=max(0,math.sin(pi*cl((t-13.55)/.5)))+max(0,math.sin(pi*cl((t-14.5)/.5))); sq=max(0,math.sin(pi*cl((t-14.02)/.25)))
        bale(c,x0+770,G+62-95*h,1.0,t,1,0 if t<13.2 else (.7 if 13.2<t<15.2 else 0),sq)
        if 13.4<t<15.6:
            for k in range(12): r=random.Random(k); u=cl((t-13.55-.03*k)/1.6); yy=G-80-260*u+420*u*u; at(c,x0+770+(k-5.5)*38*u*1.2,yy,1,lambda:limb(c,-14,0,14,0,6,'ffd65a',),k+t*3) if 0<u<1 else 0
        k=ez((t-20.0)/1.5); 
        if t>19.5: cs=.42+.78*k; at(c,x0+1330-10*k,G-10+100*k-hop(t,10)*k,cs,lambda:cow(c,t,an(0,t),1 if t<21.5 or t>27.4 else 0,-1))
        fw=1 if (11<t<15.3 or 19.5<t<23.4) else 0
        farmer(c,x0+330,G+92-hop(t,10 if t>5 else 5),1.35,t,o,fw,0,1 if 15.5<t<19.2 or 25.95<t<27.4 else 0,.03*math.sin(bp(t)*pi))
        for k in range(3): chick(c,x0+(530,620,1010)[k],G+118+10*k-hop(t+.13*k,14),.95,t,1,k)
        label(c,t,'Cow',L[3][2][1],25.95,x0+1330,250,'a8673a'); says(c,t,4,x0+1290,250)
    # ---------- 2 windmill and sunflowers wake up
    if vis('mill'):
        x0=S['mill']-X; windmill(c,x0+1270,G-10,1.0,t*.9*ez((t-28.6)/1.5)+.3)
        for k in range(4): op=ez((t-29.3-.22*k)/.6); sunflower(c,x0+(1480,1610,1745,1870)[k],G+60+(k%2)*30,.95+.1*(k%2),t,op,al*(op>.9),k)
        loud=36.6<t<39.6; ev=40.6<t<43.6
        at(c,x0+890,G+80-hop(t),1.0,lambda:cow(c,t,al,pk*1.,0),.03*math.sin(bp(t)*pi))
        waves(c,x0+500,G-150,t,36.7,39.6,'ffffff')
        farmer(c,x0+360,G+92-hop(t),1.35,t,al,1 if ev or t<30.6 else 0,.75+.25*math.sin(t*6) if loud else 0,1 if 32.3<t<36 else 0,.03*math.sin(bp(t)*pi))
        for k in range(3): chick(c,x0+(560,1180,1290)[k],G+122-hop(t+.13*k,18),.95,t,1,k)
        chorus_words(c,t,5,x0+560,250)
        for k in range(6):
            u=(t*.32+k/6)%1; f=ez((t-32.4)/.5)*ez((36.4-t)/.5); note(c,x0+1080-420*u+20*math.sin(t*2+k),470-60*u+50*(k%2),1.0*math.sin(pi*u)*f,NC[k%5])
        q=show(36.7,39.8,t,.4); 
        if q>.01: txt(c,'LOUD!' if t<L[7][3][1] else 'CLEAR!',x0+930,240,170,'ffd84a','e0463c',.2,q,.03*math.sin(t*6))
    # ---------- 3 the pig in the muddy sink
    if vis('pig'):
        x0=S['pig']-X; fence(c,x0+140,x0+1900,G-6)
        tx=x0+1240; ty=G+100; at(c,tx,ty,1.18,lambda:trough(c,0,0,t,True))
        up=45*ez((t-46.2)/.4)-hop(t,12); 
        c.save(); c.translate(tx-40,ty-205-up); c.scale(1.35,1.35); ell(c,0,60,118,86,'f9a8b8'); c.translate(0,150); pig(c,t,an(1,t),0,True); c.restore()
        # mud splashes and spots
        for dx,dy,r in ((-60,-10,15),(62,34,12)): ell(c,tx-40+dx*1.35,ty-215-up+dy*1.1,r*1.5,r,'8a5733',.4)
        at(c,tx,ty,1.18,lambda:trough(c,0,0,t,False))
        if 47.3<t<49.8:
            for k in range(10):
                u=(t*.9+k*.37)%1; f=ez((t-47.35)/.3)*ez((49.8-t)/.4); circ(c,tx-40+(1 if k%2 else -1)*(215+(k*23)%70+60*u),ty-200-260*u+330*u*u,(9+6*(k%3))*f*(1-u*.4)+.1,'8a5733')
        farmer(c,x0+400,G+92-hop(t,10),1.35,t,o,1 if t<48.8 else 0,0,1 if 51.3<t<53 else 0,.03*math.sin(bp(t)*pi))
        for k in range(2): chick(c,x0+(620,720)[k],G+118-hop(t+.13*k,14),.95,t,1,k)
        label(c,t,'Pig',L[9][2][1],51.35,tx-40,215,'ee5f86'); says(c,t,10,tx-40,225)
    # ---------- 4 the grey sheep on the green hill
    if vis('sheep'):
        x0=S['sheep']-X; c.move_to(x0+560,G+140); c.curve_to(x0+800,G-110,x0+1500,G-150,x0+1960,G+150); c.close_path(); col(c,'8fd96d'); c.fill()
        r=random.Random(4)
        for k in range(12): xx=x0+760+88*k; flower(c,xx,G+60-66*math.sin(pi*cl((k+1)/13))+60*r.random(),('ffffff','ffe27a')[k%2],.8)
        for k in range(8): box(c,x0+20+k*66,G-62,60,34,12,('c9cdd8','b4b9c6')[k%2]); box(c,x0-10+k*66,G-26,60,36,12,('b4b9c6','c9cdd8')[k%2])
        at(c,x0+1250,G+42-hop(t,12),1.5,lambda:sheep(c,t,an(2,t)))
        # a butterfly that visits
        bx,by=x0+960+170*math.sin(t*.9),400+50*math.sin(t*1.7); fl=.45+.55*abs(math.sin(t*9))
        for s in (-1,1): ell(c,bx+s*20*fl,by-8,22*fl,26,'ff9ac0'); ell(c,bx+s*15*fl,by+20,15*fl,17,'ffc21f')
        limb(c,bx,by-20,bx,by+28,8,'4a3560')
        farmer(c,x0+380,G+92-hop(t,10),1.35,t,o,1 if t<57.2 else 0,0,1 if 59.7<t<61.4 else 0,.03*math.sin(bp(t)*pi))
        label(c,t,'Sheep',L[11][2][1],59.75,x0+1320,215,'6f7588'); says(c,t,12,x0+1300,225)
    # ---------- 5 tractor ride along the lane
    if 61.3<t<79:
        ra=max(-60,8250-X); rb=min(1980,12950-X); box(c,ra,G+34,rb-ra,76,38,'e6c28c')
        [ell(c,i*240-X,G+80,40,6,'d3a96c') for i in range(35,54)]
        dx=max(0,8400-X)-max(0,X-10990); spin=X/70+dx/70; bn=5*abs(math.sin(t*8)); ev=74.4<t<77.4; ear=66.1<t<69.8; loud=70.3<t<73.5
        cx,gy2=dx+640,G+100
        cart(c,cx,gy2-bn,spin,900,True)
        for k,(xx,s,f) in enumerate(((-290,.92,lambda:cow(c,t,al)),(20,.95,lambda:pig(c,t,al)),(300,.98,lambda:sheep(c,t,al)))): at(c,cx+xx,gy2-90-bn-hop(t+.12*k,20),s,f,.03*math.sin(bp(t)*pi+k))
        cart(c,cx,gy2-bn,spin,900,False)
        tx=dx+1400; farmer(c,tx-60,gy2-150-bn-hop(t,6),1.1,t,al,1 if ev or t<64.4 else 0,.75+.25*math.sin(t*6) if loud else 0,1 if ear else 0)
        tractor(c,tx,gy2-bn,t,spin)
        waves(c,tx+190,430,t,70.5,73.4,'ffffff')
        chorus_words(c,t,13,dx+520,215)
        for k in range(6):
            u=(t*.32+k/6)%1; f=ez((t-66.2)/.5)*ez((70.2-t)/.5); note(c,dx+560+120*k+20*math.sin(t*2+k),420-190*u,1.0*math.sin(pi*u)*f,NC[k%5])
        q=show(70.45,73.6,t,.4)
        if q>.01: txt(c,'LOUD!' if t<L[15][3][1] else 'CLEAR!',dx+760,220,170,'ffd84a','e0463c',.2,q,.03*math.sin(t*6))
    # ---------- 6 duck on the pond out back
    if vis('pond'):
        x0=S['pond']-X; house(c,x0+560,G-20,'ffe9c9','6f8fd8',1.0)
        ell(c,x0+1250,G+56,700,132,'5f9f52'); ell(c,x0+1250,G+52,676,118,'63bdf0'); ell(c,x0+1250,G+40,610,88,'86d0f8')
        for k in range(6): u=.5+.5*math.sin(t*1.2+k); limb(c,x0+820+k*160,G+4+(k*47)%104,x0+880+k*160+30*u,G+4+(k*47)%104,6,'c9ecff')
        for xx,yy in ((800,G+70),(1690,G+36),(1600,G+112)): ell(c,x0+xx,yy,58,19,'4fae5a'); flower(c,x0+xx+10,yy+2,'ffb3cf',.9)
        for k in range(5): xx=x0+1790+k*24; limb(c,xx,G+50,xx+8*math.sin(t*1.5+k),G-150-30*(k%2),7,'4f9a48'); ell(c,xx+8*math.sin(t*1.5+k),G-160-30*(k%2),10,34,'8a5a3c')
        dxx=x0+1230+60*math.sin((t-78.7)*.7); dy=G+52+6*math.sin(t*3)
        for k in range(3): u=(t*.5+k/3)%1; c.save(); c.translate(dxx,dy-6); c.scale(1,.2); c.new_sub_path(); c.arc(0,0,170+150*u,0,2*pi); c.restore(); c.set_line_width(6); col(c,'ffffff',.7*(1-u)); c.stroke()
        c.save(); c.rectangle(0,0,1920,dy+2); c.clip(); at(c,dxx,dy+58-hop(t,8),1.65,lambda:pondduck(c,t,an(3,t)),.04*math.sin(t*3)); c.restore()
        for k in range(8):       # wet little drops
            u=(t*.9+k*.29)%1; f=ez((t-82.9)/.4)*ez((85.2-t)/.4); s=1 if k%2 else -1; 
            if f>0: ell(c,dxx+95+s*(150+110*u),dy-330-90*math.sin(pi*u)+150*u,9*f+.1,13*f+.1,'5fb8f0')
        farmer(c,x0+330,G+92-hop(t,10),1.35,t,o,1 if t<82.6 else 0,0,1 if 85<t<86.8 else 0,.03*math.sin(bp(t)*pi))
        label(c,t,'Duck',L[17][2][1],85.0,x0+1290,205,'ff8a1f'); says(c,t,18,x0+1290,215)
    # ---------- 7 the dancing horse
    if vis('horse'):
        x0=S['horse']-X
        for k in range(3): c.save(); c.translate(x0+1500+k*0,0); c.restore()
        box(c,x0+1420,G-330,440,330,12,'c98a4e'); c.move_to(x0+1385,G-320); c.line_to(x0+1640,G-450); c.line_to(x0+1895,G-320); c.close_path(); col(c,'4f8f8a'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(20); c.stroke_preserve(); c.fill()
        box(c,x0+1530,G-250,220,250,12,'5b3a2c'); box(c,x0+1530,G-120,220,120,10,'e0a560'); limb(c,x0+1545,G-108,x0+1735,G-14,10,'c98a4e')
        fence(c,x0+90,x0+1420,G-4,'d9a066','c08748'); ell(c,x0+1130,G+92,330,44,'e6c28c')
        dn=89.05<t<91.1; j=(hop(t,34) if dn else hop(t,10)); at(c,x0+1090,G+100-j,1.05,lambda:horse(c,t,an(4,t),0,(t*9) if dn else 0),.05*math.sin(bp(t)*pi) if dn else 0)
        if dn or t<91.6:
            for k in range(5): u=(t*.5+k/5)%1; f=ez((t-89.1)/.4)*ez((91.5-t)/.4); note(c,x0+760+170*k,560-230*u,.95*math.sin(pi*u)*f,NC[k])
        farmer(c,x0+400,G+92-(hop(t,26) if dn else hop(t,10)),1.35,t,o,1 if t<89 else 0,.4+.5*abs(math.sin(bp(t)*pi)) if dn else 0,1 if 93.5<t<95.4 else 0,(.09 if dn else .03)*math.sin(bp(t)*pi))
        label(c,t,'Horse',L[19][2][1],93.5,x0+1230,150,'8f5a34') if not dn else None
        says(c,t,20,x0+1180,130)
    # ---------- 8 everybody together
    if vis('yard'):
        x0=S['yard']-X; barn(c,x0+960,G-30,.98,.9)
        cc=['f0433f','ffc21f','2fa35a','2f7bea','9a4fd0']
        for side in (0,1):
            a,b=(x0+40,250),(x0+700,300)
            if side: a,b=(x0+1220,300),(x0+1880,280)
            c.move_to(*a); c.curve_to(a[0]+200,a[1]+90,b[0]-200,b[1]+90,*b); c.set_line_width(5); col(c,'ffffff'); c.stroke()
            for k in range(8):
                u=(k+.5)/8; xx=a[0]+(b[0]-a[0])*u; yy=a[1]+(b[1]-a[1])*u+270*u*(1-u); c.move_to(xx-24,yy-6); c.line_to(xx+24,yy-6); c.line_to(xx+4*math.sin(t*3+k),yy+46); c.close_path(); col(c,cc[k%5]); c.fill()
        if t>101.8:
            f=ez((t-101.8)/.4)*ez((109.6-t)/.8)
            for k in range(50): r=random.Random(k+70); y=-60+1000*((r.random()+(t-101.8)*(.08+.05*r.random()))%1); at(c,40+1840*r.random()+36*math.sin(t*1.2+k),y,1,lambda:box(c,-13*f,-9*f,26*f+.1,18*f+.1,5*f,cc[k%5]),t*1.3+k)
        party=ez((t-101.8)/.3)*ez((104.2-t)/.6); end=t>104.2
        F=[(520,.92,0,lambda:cow(c,t,max(an(0,t),al))),(850,.95,1,lambda:pig(c,t,max(an(1,t),al))),(1140,.95,2,lambda:sheep(c,t,max(an(2,t),al))),(1425,.95,3,lambda:pondduck(c,t,max(an(3,t),al),True)),(1728,.78,4,lambda:horse(c,t,max(an(4,t),al)))]
        for xx,s,k,f in [F[q] for q in (4,3,2,1,0)]:
            w=L[21][k]; u=(t-w[1])/.45; up=75*math.sin(pi*u) if 0<u<1 else 0; up+=(hop(t+.06*k,16+34*party) if t>98.4 else 0)
            at(c,x0+xx,G+(92 if k%2 else 74)-up,s,f,(.04+.04*party)*math.sin(bp(t)*pi+k) if t>98.4 else 0)
        farmer(c,x0+190,G+96-hop(t,12+30*party),1.25,t,max(o,al),1 if end or 99.6<t<101.8 else 0,.6+.4*abs(math.sin(bp(t)*pi)) if party>.3 else 0)
        for k in range(3): chick(c,x0+(360,1010,1560)[k],G+136-hop(t+.13*k,18),.9,t,1,k)
        for (xx,s,k,f),w0,h,yy in zip(F,('Moo!','Oink!','Baa!','Quack!','Neigh!'),('a8673a','ee5f86','6f7588','ff8a1f','8f5a34'),(300,390,350,410,262)):
            q=show(L[21][k][1]-.03,99.5,t,.3)
            if q>.01: txt(c,w0,x0+xx+(60,60,40,60,-60)[k],yy,96,'ffffff',h,.26,q,.04*math.sin(t*5+k))
        q=show(L[22][3][1]-.03,104.1,t,.4)
        if q>.01: txt(c,'Hooray!',960,190,210,'ffd84a','e0463c',.2,q,.03*math.sin(t*6))
    # ---------- titles
    def title(a,b2):
        q=show(a,b2,t,.6)
        if q>.01: txt(c,'Good Morning',730,150,165,'ffffff','d9502f',.2,q,.012*math.sin(t*3)); txt(c,'Farm',560,330,215,'ffd84a','d9502f',.2,q,-.015*math.sin(t*3))
    title(.25,2.95); title(5.5,10.95)
    q=show(3.0,5.4,t,.45)
    if q>.01: txt(c,'G9 Kids!',730,250,235,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    q=show(15.6,19.3,t,.4)
    if q>.01 and t<19.4: txt(c,'?',900,300,240,'ffd84a','2f6fd0',.22,q,.12*math.sin(t*4))
    q=back((t-104.6)/.6) if t>104.6 else 0
    if q>.01: txt(c,'Bye bye!',960,160,210,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*4))
    q=back((t-105.3)/.6) if t>105.3 else 0
    if q>.01: txt(c,'G9 Kids',960,325,120,'ffffff','ff7a3d',.22,q)
    lyrics(c,t,L,until=104.4); logo_fade(c,t,DUR)
if __name__=='__main__': main(frame,sys.argv)
