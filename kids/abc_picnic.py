from abckit import *
DUR=112.4; G=870
L[1][0][1:]=[13.2,13.4]; L[1][1][1:]=[13.43,13.6]
w=lambda i,k:L[i][k][1]
O=lambda t:sing(t)
bo=lambda t,s,a=.13,k=5:a*math.exp(-(t-s)*k)*math.cos((t-s)*11) if t>s else 0
ap=lambda t,s,d=.45:back((t-s)/d) if t>s else 0
PG=[0,13.2,16.92,20.44,23.79,27.27,42.9,46.67,49.98,53.39,56.81,60.21,63.60,66.94,70.36,73.80,77.17,80.57,83.96,87.37,90.95,999]
def camx(t):
    x=0
    for p in range(1,21): x+=ez((t-PG[p]+.62)/.8)
    return x
SKY=[('7fd0ff','f3fbff','a8df8a','8bd177','76c667')]*21
SKY[10]=('3d4a9c','98a3e6','5a7fae','4a8a94','4a9a80'); SKY[9]=('8fd4ff','fff6cf','b9e48c','9cd878','84cc68'); SKY[11]=('9fd8ff','ffeed2','b5e08a','94d274','7cc766')
SKY[14]=('6cc8ff','fff4c8','a8df8a','8bd177','76c667'); SKY[15]=('93b9d8','dcecf6','9ccf96','82c284','6fb872'); SKY[13]=('8fd8ff','fdf3ff','a8df8a','8bd177','76c667'); SKY[20]=('ffa98c','ffe9b4','c9b3dc','a9c79a','86c878')
def skyat(X):
    i=int(X); f=X-i; j=min(20,i+1); f=ez(f); return [mh(a,b,f) for a,b in zip(SKY[i],SKY[j])]
def world(c,t,X):
    top,bot,h1,h2,g=skyat(X); vgrad(c,0,820,top,bot); px=X*1920; n=max(0,1-abs(X-10))
    if n>0:
        r=random.Random(2)
        for j in range(60): x,y=1920*r.random(),620*r.random(); c.arc(x,y,2+2.2*r.random(),0,2*pi); c.set_source_rgba(1,1,.92,n*(.6+.3*math.sin(t*.9+j))); c.fill()
    for k in range(6): cloud(c,(k*430+60-px*.12+t*7)%2580-260,110+(k*83)%170,.75+.14*(k%3),.95*(1-.75*n))
    for base,am,per,par,h in ((720,36,210,.25,h1),(775,22,160,.5,h2)):
        c.move_to(-60,1200); [c.line_to(x,base-am*math.sin((x+px*par)/per)-am*.35*math.sin((x+px*par)/per*2.3)) for x in range(-60,2000,24)]; c.line_to(2000,1200); c.close_path(); col(c,h); c.fill()
    for k in range(int(px*.5//560)-1,int(px*.5//560)+5): x=k*560-px*.5+140; treep(c,x,795,.42+.08*(k%3),t,0,k%2==0,False) if n<.5 else treep(c,x,795,.42+.08*(k%3),t,0,False,False)
    c.move_to(-60,1200); [c.line_to(x,812+8*math.sin((x+px)/260)) for x in range(-60,2000,24)]; c.line_to(2000,1200); c.close_path(); col(c,g); c.fill()
    for k in range(int(px//380)-1,int(px//380)+7): x=k*380-px; bloom(c,x+60,960+(k*37)%50,.42,('ffffff','ffd35a','ff9fc0')[k%3],t,k)
def let(c,ch,x,y,t,s,z=235):
    """white letter waits, lights up in colour when its name is sung"""
    on=t>s-.03; k=1+(.22*math.exp(-(t-s)*5) if on else .02*math.sin(t*2+x)); h=lc(ch); y-=16*math.exp(-max(0,t-s)*5) if on else 0
    txt(c,ch+' '+ch.lower(),x,y,z,h if on else 'ffffff','ffffff' if on else mh(h,'ffffff',.45),.2,k,.02*math.sin(t*2))
def at(c,x,y,s,f,rot=0):
    if s<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); f(); c.restore()
hop=lambda t,s,h=50,d=.42:h*abs(math.sin(pi*cl((t-s)/d))) if s<t<s+d else 0
bt=lambda t,k=0:math.sin(beatph(t)*pi/2+k)
# ------- pages (local x 0..1920)
def p0(c,t):
    u=ez((t-.4)/1.4); treep(c,1560,850,1.25,t,.5*(7<t<9),True,True,.01*math.sin(t))
    blanket(c,960-700*u-1,960+700*u+1,800,925)
    for i,(k,x) in enumerate((('bear',420),('cat',700),('bunny',980),('duck',1250))):
        q=ez((t-.9-i*.3)/1.0); xx=x-1500*(1-q); y=895-(26*abs(math.sin(t*8+i)) if q<1 else 14*abs(bt(t,i)));  fr(c,xx,y,1.35,t,k,(.7*abs(math.sin(t*9)) if 5.1<t<6.2 else 0),'u' if 5<t<7 else (-96,60),'w' if t<5 or t>7 else 'u',rot=.04*bt(t,i))
    for i,ch in enumerate('ABC'):
        q=ap(t,7.6+i*.35); y=640-0*i
        if q>0: at(c,(560,840,1115)[i],470-60*abs(math.sin((t-7.6-i*.35)*2.6))*0-14*abs(bt(t,i)),q,lambda:(box(c,-62,-62,124,124,24,lc(ch)),box(c,-50,-50,100,100,18,'ffffff'),txt(c,ch,0,0,104,lc(ch),'ffffff',.05)))
def p1(c,t):
    blanket(c,90,1830,812,930,'7fc4f5'); a,b=w(1,0),w(1,4); A,B=w(1,3),w(1,7)
    fr(c,215,905,1.4,t,'bear',O(t),(-78,130),(112,60),rot=.03*bt(t)); at(c,560,890-hop(t,A),1.35*(1+bo(t,A)),lambda:apple(c,t,O(t)*(t<15.1)),.03*bt(t)); let(c,'A',560,215,t,a)
    y=885-(150*abs(math.sin((t-B)*4.2)) if t>B else 0); sq=0
    fr(c,1720,905,1.4,t,'duck',O(t),'u' if t>B else (-112,60),'u' if t>B else 'd',rot=.03*bt(t,1)); at(c,1380,y,1.2*(1+.5*bo(t,B)),lambda:ball(c,t,0,(t-B)*3 if t>B else 0)); let(c,'B',1400,215,t,b)
def p2(c,t):
    blanket(c,160,1760,812,930,'ffc46b'); s=w(2,3); inv=w(2,5); al=w(2,7)
    P=[('bear',560),('bunny',780),('duck',1420),('panda',1660)]
    for i,(k,x) in enumerate(P): g=t>al-.15+i*.08; fr(c,x,900-(14*abs(bt(t,i)) if g else 0),1.15,t,k,.6 if g and t<al+.5 else 0,'u' if g else 'd','u' if g else 'd',look=(.6 if x<1100 else -.6))
    fr(c,1100,900-hop(t,s,40),1.95*(1+.5*bo(t,s)),t,'cat',O(t),'w' if t>inv else 'd','w')
    for i,(k,x) in enumerate(P):
        u=ez((t-inv-.1*i)/.95)
        if u>0: sd=-1 if x<1100 else 1; x0=1100+sd*200; x1=x+sd*108; ex,ey=x0+(x1-x0)*u,575+(690-575)*u-90*math.sin(pi*u); at(c,ex,ey,.75,lambda:(box(c,-52,-34,104,68,8,'ffffff'),tri(c,[(-46,-30),(46,-30),(0,8)],'ffd9e4',4),heart(c,0,-2,15)),.2*math.sin(t*5+i)*(1-u))
    let(c,'C',300,250,t,w(2,0),270)
def p3(c,t):
    blanket(c,90,1830,812,930,'a6dc7a'); D,E=w(3,3),w(3,7); d=t>D
    fr(c,520,905-hop(t,D,60),1.8*(1+.5*bo(t,D)),t,'duck',O(t)*(t<21.9),(-116,70+30*math.sin(t*12)) if d else 'd',(116,70-30*math.sin(t*12)) if d else 'd',rot=.07*bt(t)*d); let(c,'D',520,190,t,w(3,0),220)
    k=ez((t-E-.08)/.3); at(c,1400,905,1.2*(1+.4*bo(t,E)),lambda:egg(c,t,O(t),k),.035*math.sin(t*22)*(E-.5<t<E+.2)); let(c,'E',1400,190,t,w(3,5),220)
def p4(c,t):
    ell(c,1130,880,720,82,'8fd6f0'); ell(c,1130,874,690,68,'b5e8f8')
    HP=[(w(4,3)-.1,640,1010),(w(4,6),1010,1370),(w(4,7)-.05,1370,1660)]; xs=[640,1010,1370,1640]
    for x in xs: ell(c,x,892,128,28,'4fa845'); ell(c,x,886,120,24,'74cb62'); tri(c,[(x+10,888),(x+110,872),(x+112,900)],'b5e8f8',2)
    x,y,lg,rt=640,880,0,0
    for s,a,b in HP:
        u=(t-s)/.52
        if u>=1: x=b
        elif u>0: x=a+(b-a)*ez(u); y=880-250*math.sin(pi*u); lg=math.sin(pi*u); rt=.12*math.cos(pi*u)*-1
    x=min(x,1640); at(c,x,y,1.12*(1+.05*math.sin(t*3)*(lg==0)),lambda:frog(c,t,O(t),lg),rt); let(c,'F',310,240,t,w(4,0),270)
TREATS=[('A',apple),('I',lambda c,t,o:icecream(c,t,o,1)),('O',orange),('J',jam),('L',lemon)]
def party(c,t,tt,tile,late):
    """friends on cushions under the big tree"""
    X=[300,625,960,1295,1620]; K_=['bear','cat','duck','bunny','panda']
    for i,x in enumerate(X): ell(c,x,905,128,30,mh(LC[i],'ffffff',.25)); ell(c,x,897,118,24,mh(LC[i],'ffffff',.5))
    return X,K_
def bigtree(c,t,g=0):
    treep(c,960,850,1.95*(1+.03*g),t,0,True,False,.006*math.sin(t*.9))
def p5(c,t):
    g=sum(bo(t,w(6,k),.9,4) for k in (2,3)); bigtree(c,t,g); blanket(c,110,1810,815,935,'ff8f8f')
    X,KK=party(c,t,0,0,1); sit=w(5,5)
    tr=w(7,4)
    for i,(x,k) in enumerate(zip(X,KK)):
        if i==2: continue
        q=ez((t-27.3-i*.16)/1.1); xx=x+(1500 if i>2 else -1500)*(1-q); st=t>sit
        fr(c,xx,(905 if st else 885)-(24*abs(math.sin(t*9+i)) if q<1 else (hop(t,sit-.2,40)+8*abs(bt(t,i)))),1.25,t,k,O(t),'u' if tr<t<tr+.8 or t>40.2 else 'd','w' if t<sit or (30.5<t<33.3) else ('u' if tr<t<tr+.8 or t>40.2 else 'd'),sit=st)
    # Duck looks for a place, then sits in the middle
    ds=w(8,6)
    if t>36.6:
        q=ez((t-36.9)/1.5); x=-250+ (640-(-250))*0+ (960+250)*q; st=t>ds
        fr(c,x,(905 if st else 893)-(24*abs(math.sin(t*9)) if q<1 else 0)-hop(t,ds-.3,70),1.25,t,'duck',O(t),'u' if t>ds else 'd','u' if t>ds else 'd',sit=st,look=.8*math.sin((t-36.9)*3.4)*(t<39.2))
    elif t>30: 
        a=back((t-30)/.5)*ez((37.9-t)/.4) if t<37.9 else 0
        if a>.02: txt(c,'?',960,800-10*abs(bt(t)),150*1,'ffd42e','2f7bea',.2,a)
    # treats: letter blocks float down and turn into treats
    for i,(ch,f) in enumerate(TREATS):
        s=w(7,1)+i*.12; u=(t-s)/1.1
        if u<=0: continue
        x=X[i]+(118 if i!=2 else 118); y=300+(905-300)*ez(u); k=ez((t-tr-.05*i)/.3)
        if k<1: at(c,x,y-70*(1-0),1*(1-k)+.001,lambda:(box(c,-52,-52,104,104,20,lc(ch)),txt(c,ch,0,0,96,'ffffff',lc(ch),.05)),.2*math.sin(t*3+i)*(1-ez(u)))
        at(c,x,912,.36*back(k)+.001,lambda:f(c,t,0))
    for i,ch in enumerate('ABC'):
        s=w(5,i); q=ap(t,s,.35)*ez((34.2-t)/.4)
        if q>.01: txt(c,ch,640+i*320,190-8*abs(bt(t,i)),260,lc(ch),'ffffff',.22,q,.04*math.sin(t*3+i))
def p6(c,t):
    blanket(c,90,1830,812,930,'c5aaf2'); A,B=w(9,3),w(9,7)
    fr(c,215,905,1.35,t,'bunny',O(t)*(t<44.8),'d',(110,56),rot=.03*bt(t)); at(c,570,900-hop(t,A),1.45*(1+bo(t,A)),lambda:grapes(c,t,O(t)*(t<44.8)),.03*bt(t)); let(c,'G',570,190,t,w(9,0),220)
    q=ez((t-B+.12)/.35); y0=-330*(1-q)
    fr(c,1400,905,1.75*(1+.3*bo(t,B)),t,'bear',O(t)*(t>44.8),'d' if t<B else (-86,-30),'d' if t<B else (86,-30),hat=lambda c:(c.save(),c.translate(0,-58+y0),sunhat(c,.78),c.restore())); let(c,'H',1130,250,t,w(9,5),220)
def p7(c,t):
    blanket(c,160,1760,812,930,'ff9fc0'); n=1+ap(t,w(10,3))+ap(t,w(10,4))+ap(t,w(10,5))+ap(t,w(10,6)); big=t>w(10,5)
    for k,x,lk in (('duck',690,.5),('cat',1430,-.5)): fr(c,x,900-(26*abs(bt(t,x)) if big else 0),1.35,t,k,O(t)*.8,'u' if big else 'd','u' if big else 'd',look=lk)
    at(c,1060,905,1.0*(1+.3*bo(t,w(10,3))),lambda:icecream(c,t,O(t),n,t>w(10,6)),.02*math.sin(t*2.4)); let(c,'I',310,250,t,w(10,0),270)
    if t>w(10,6): [sparkle(c,780+j*110+60*(j>2),200+90*(j%2),34*math.sin(pi*cl((t-w(10,6)-j*.07)/.9))) for j in range(6)]
def p8(c,t):
    blanket(c,90,900,812,930,'ff8f8f'); A,B=w(11,3),w(11,7)
    fr(c,235,905,1.35,t,'panda',O(t)*(t<51.5),'d',(112,50),rot=.03*bt(t)); at(c,570,900-hop(t,A),1.3*(1+bo(t,A)),lambda:jam(c,t,O(t)*(t<51.5)),.03*bt(t)); let(c,'J',570,215,t,w(11,0),230)
    up=ez((t-51.4)/.9); kx=1500+50*math.sin(t*1.3); ky=700-240*up+16*math.sin(t*2.1); s=1.0*(1+bo(t,B)); hx0,hy=1190+98*1.35,905-1.35*166
    c.move_to(hx0,hy); c.curve_to(hx0+60,hy-40,kx-60,ky+120,kx,ky+20); c.set_line_width(4); col(c,'ffffff'); c.stroke()
    fr(c,1190,905-hop(t,B,40),1.35,t,'bunny',O(t)*(t>51.5),'d','u',look=.5); kite(c,kx,ky,s,t,O(t)*(t>51.5)); let(c,'K',1190,215,t,w(11,5),230)
def p9(c,t):
    blanket(c,160,1760,812,930,'9fdc8a'); s=w(12,3); y,b=w(12,5),w(12,7)
    gl=ez((t-y)/.6)
    for j in range(12):
        a=j*pi/6+t*.25; r0,r1=330,330+(110+40*ez((t-b)/.4))*gl
        if gl>.02: limb(c,1080+r0*math.cos(a),620+r0*.9*math.sin(a),1080+r1*math.cos(a),620+r1*.9*math.sin(a),24*gl,'ffe45e')
    for k,x in (('cat',620),('duck',1560)): fr(c,x,900-(20*abs(bt(t,x)) if t>b else 0),1.35,t,k,O(t)*.8,'u' if t>b else 'd','u' if t>b else 'd',look=.5 if x<1000 else -.5)
    at(c,1080,895-hop(t,s,60),1.9*(1+bo(t,s)),lambda:lemon(c,t,O(t)),.04*bt(t)); let(c,'L',300,250,t,w(12,0),270)
def p10(c,t):
    A,B=w(13,3),w(13,7); moonp(c,540,520-10*math.sin(t),150*(1+bo(t,A)),t,O(t)*(t<58.4)); let(c,'M',540,180,t,w(13,0),220)
    for k,x in (('bear',400),('bunny',690)): fr(c,x,925,1.0,t,k,0,'d','d',sit=True,look=.3 if x<540 else -.3)
    box(c,1800,300,150,560,30,'7a5545'); [circ(c,x,y,r,'3f8a72') for x,y,r in ((1760,250,120),(1900,220,150),(1880,340,120))]
    at(c,1420,740,1.35*(1+.6*bo(t,B)),lambda:nestp(c,t,O(t)*(t>58.4))); let(c,'N',1380,250,t,w(13,5),220)
def p11(c,t):
    blanket(c,160,1760,812,930,'ffc46b'); s=w(14,3); lv=w(14,7); h=t>lv
    fr(c,770,900,1.5,t,'bear',O(t),'d',(118,64) if h else 'd',look=.5,rot=.07*h); fr(c,1430,900,1.5,t,'cat',O(t)*.7,(-118,64) if h else 'd','d',look=-.5,rot=-.07*h)
    at(c,1100,900-hop(t,s,60),1.55*(1+bo(t,s)),lambda:orange(c,t,O(t)),.04*bt(t)); let(c,'O',310,250,t,w(14,0),270)
    for j in range(7):
        u=(t-lv-.1*j)/1.1
        if 0<u<1: heart(c,820+j*95,470-170*u,34*math.sin(pi*u))
def p12(c,t):
    A,B=w(15,3),w(15,7); 
    for j,x in enumerate((90,170,860)): limb(c,x,850,x+10*math.sin(t+j),330+40*j,26,'8fcb5a'); [limb(c,x-13,850-90*m,x+13,850-90*m,6,'6fae44') for m in range(1,6)]; [ell(c,x+30*q,420+40*j+60*m,38,12,'7ac05a',.5*q) for m in range(2) for q in (-1,1)]
    fr(c,500,905-hop(t,A,50),1.75*(1+.5*bo(t,A)),t,'panda',O(t)*(t<65.2),'d',(80,40)); hx0,hy=500+80*1.75,905-1.75*140; limb(c,hx0-16,hy+70,hx0+34,hy-150,22,'8fcb5a'); [ell(c,hx0+34+q*30,hy-150+10*abs(q),36,12,'63b04a',.6*q) for q in (-1,1)]; let(c,'P',500,190,t,w(15,0),220)
    c.move_to(1180,935); c.line_to(1700,935); c.line_to(1590,815); c.line_to(1290,815); c.close_path(); col(c,'f0607a'); c.fill(); box(c,1262,520,360,340,50,'ffd97a'); box(c,1290,548,304,320,40,'f58aa0')
    at(c,1440,915,1.05*(1+.5*bo(t,B)),lambda:queen(c,t,O(t)*(t>65.2),t>B)); let(c,'Q',1130,250,t,w(15,5),220)
def p13(c,t):
    s=w(16,3); fq=ez((t-s+.1)/1.5); big=w(16,5); rainbow(c,1060,900,740*(1+.012*math.sin(t*2)*(t>big)),50,fq); 
    [cloud(c,1060+q*615,880,1.35) for q in (-1,1)]
    for i,(k,x) in enumerate((('bear',800),('duck',970),('bunny',1140),('cat',1310))): fr(c,x,925-(20*abs(bt(t,i)) if t>big else 0),1.02,t,k,O(t),'u' if t>s else 'd','u' if t>s else 'd')
    let(c,'R',250,230,t,w(16,0),250)
def p14(c,t):
    A,B=w(17,3),w(17,7); sunp(c,540,560,150*(1+bo(t,A)),t,O(t)*(t<71.9),t>A); let(c,'S',540,170,t,w(17,0),200)
    fr(c,250,915,1.05,t,'cat',0,'u','u',rot=.04*bt(t)); fr(c,830,915,1.05,t,'bunny',0,'u','u',rot=-.04*bt(t))
    treep(c,1440,890,1.2*(1+.6*bo(t,B)),t,O(t)*(t>71.9),True,True,.03*math.sin(t*2.2)); let(c,'T',1130,215,t,w(17,5),220); fr(c,1130,915,1.05,t,'panda',0,'d','u',look=.5)
def p15(c,t):
    s=w(18,3); q=.12+.88*back((t-s+.08)/.5) if t>s-.08 else .12; you,me=w(18,5),w(18,8)
    for j in range(46):
        r=random.Random(j); u=(r.random()+t*(.55+.2*r.random()))%1; x=2000*r.random()-40; y=-20+930*u
        if abs(x-1080)<390*q and y>330: continue
        ell(c,x,y,4.5,11,'6fb4e8')
    [ell(c,x,930,90,13,'a9d8f0') for x in (640,1080,1560)]
    c.save(); c.translate(1080,800); c.scale(q,1); umbrella(c,0,0,1.3); c.restore()
    fr(c,920,915-hop(t,you,60),1.5,t,'duck',O(t),'d',(100,60),look=.4); fr(c,1240,915-hop(t,me,60),1.5,t,'bear',O(t),(-100,60),'d',look=-.4)
    for e,x in ((you,920),(me,1240)):
        u=(t-e)/1.2
        if 0<u<1: heart(c,x,440-50*u,40*math.sin(pi*u))
    let(c,'U',310,250,t,w(18,0),270)
def p16(c,t):
    A,B=w(19,3),w(19,6); c.rectangle(-60,850,1010,62); col(c,'8c93a8'); c.fill(); [box(c,k*150-40,876,80,10,5,'fff3c4') for k in range(7)]
    q=ez((t-A+.9)/1.2); at(c,-420+940*q,898,1.15*(1+.4*bo(t,A)),lambda:van(c,0,0,1,t,q*18,O(t)*(t<79))); let(c,'V',500,215,t,w(19,0),230)
    ell(c,1440,880,470,100,'4fb4e6'); ell(c,1440,870,450,84,'6cc6f0'); sp=back((t-B)/.5) if t>B else 0
    whale(c,1420,890-10*math.sin(t*2.4)-hop(t,B,50),1.2*(1+.5*bo(t,B)),t,O(t)*(t>79),sp,.03*math.sin(t*2.4)); 
    c.save(); c.rectangle(900,882,1100,200); c.clip(); ell(c,1440,880,470,100,'4fb4e6'); [limb(c,1120+j*150+20*math.sin(t*2+j),912+14*(j%2),1190+j*150+20*math.sin(t*2+j),912+14*(j%2),7,'a9e0f7') for j in range(5)]; c.restore(); let(c,'W',1400,190,t,w(19,5),220)
def p17(c,t):
    b=w(20,3); m=w(20,8); op=back((t-b)/.5) if t>b else 0
    fr(c,650,905,1.4,t,'bunny',O(t)*.8,'u' if op else 'd','u' if op else 'd',look=.5)
    at(c,1080,905,1.3*(1+.3*bo(t,b)),lambda:parcel(c,t,op,O(t)),.02*math.sin(t*24)*(80.6<t<b))
    limb(c,1560,905,1560,640,34,'a8703a'); rr(c,1440,480,250,170,70); col(c,'2f7bea'); c.fill(); box(c,1440,560,250,92,14,'2f7bea'); circ(c,1510,562,56,'1f5fc4'); txt(c,'MAIL',1622,596,44,'ffffff','1f5fc4',.15)
    fl=ez((t-w(20,5))/.3); c.save(); c.translate(1690,560); c.rotate(-pi/2*0+pi/2*(1-fl)); limb(c,0,0,0,-110,12,'ffd42e'); box(c,-4,-122,66,46,8,'f0433f'); c.restore()
    if t>m-.7: u=ez((t-m+.7)/.7); at(c,1510-0*u+40*(1-u),562,.9*u+.01,lambda:(box(c,-52,-34,104,68,8,'ffffff'),tri(c,[(-46,-30),(46,-30),(0,8)],'ffd9e4',4),heart(c,0,-2,15)))
    let(c,'X',300,250,t,w(20,0),270)
def p18(c,t):
    A,B=w(21,3),w(21,7); blanket(c,60,840,830,935,'ffd35a')
    box(c,150,760,330,150,20,'e0b074'); box(c,166,776,298,118,12,'cc9853'); txt(c,'Y',315,836,100,'ffffff','a8703a',.12)
    d=.5+.5*math.cos((t-A)*5.4+pi) if t>A else .0; sc=1.25; bx,by=300,765; hx0,hy=bx+112*sc,by-sc*(180-10)
    yy=hy+90+ (800-hy-90)*d; limb(c,hx0+20,hy,hx0+20,yy,5,'ffffff'); fr(c,bx,by,sc,t,'bear',O(t)*(t<85.6),'d',(120,10),look=.4); yoyo(c,hx0+20,yy,78,d*9,O(t)*(t<85.6),t); let(c,'Y',640,215,t,w(21,0),230)
    at(c,1430,915,1.12*(1+.3*bo(t,B)),lambda:zoo(c,t,O(t)*(t>85.6),ez((t-B+.25)/.4))); let(c,'Z',1430,190,t,w(21,5),210)
def p19(c,t):
    blanket(c,110,1810,812,935,'ff8f8f'); it=[(kite2,830,590,.55,87.5),(grapes,1120,600,.55,87.75),(orange,985,580,.55,88.0),(apple,865,672,.55,88.33),(lemon,1000,700,.5,88.6),(jam,1125,690,.52,88.85)]; al=w(22,6); yu=w(22,8)
    basket(c,980,915,1.75,False)
    for f,x,yb,s,s0 in it:
        u=(t-s0)/.45
        if u>0: at(c,x,yb-430*(1-ez(u)),s*(1+bo(t,s0+.45,.12)),lambda:f(c,t,0),.12*math.sin(x))
    basket(c,980,915,1.75,True)
    for i,(k,x) in enumerate((('bear',300),('cat',540),('bunny',1420),('duck',1660))):
        g=t>al; ins='r' if x<980 else 'l'; fr(c,x,905-(22*abs(bt(t,i)) if g else 0),1.35,t,k,O(t),(-112,40) if g else 'd',(112,40) if g else 'd',look=.4 if x<980 else -.4)
    for j in range(8):
        u=(t-yu-.05*j)/1.0
        if 0<u<1: heart(c,560+j*120,430-190*u,36*math.sin(pi*u),LC[j%6])
def kite2(c,t,o): c.translate(0,-170); kite(c,0,0,1,1.0,0,.1)
def p20(c,t):
    g=sum(bo(t,w(24,k),.9,4) for k in (2,3)); bigtree(c,t,g)
    for j in range(9): x=130+j*208; y=300+36*math.sin(j*2.1); limb(c,x,-10,x,y-40,3,'fff3d0') if 0 else None
    blanket(c,110,1810,815,935,'ffc46b'); X,KK=party(c,t,0,0,0); tr=w(25,4); al=w(26,3); e=t>al
    f=ez((t-al)/.6)*ez((112.2-t)/.8)
    if f>0:
        for k in range(34): r=random.Random(k+9); u=(r.random()+(t-al)*(.08+.05*r.random()))%1; c.save(); c.translate(1920*r.random()+40*math.sin(t*1.1+k),330+500*u); c.rotate(t*1.2+k); ell(c,0,0,14*f*math.sin(pi*u)**.5+.1,8*f*math.sin(pi*u)**.5+.1,LC[k%6]); c.restore()
    for i,(x,k) in enumerate(zip(X,KK)):
        up='u' if (tr<t<tr+1) or (al<t<106.2) else ('w' if t>106.2 or 90.9<t<93.6 else 'd'); fr(c,x,905-hop(t,al+.06*i,60)-8*abs(bt(t,i)),1.25,t,k,O(t),'u' if up=='u' else 'd',up,sit=True)
    for i,(ch,f) in enumerate(TREATS):
        s=w(25,1)+i*.14; q=ap(t,s); at(c,X[i]+122,915,.38*q+.0001,lambda:f(c,t,0))
    f1=ez((101.0-t)/.4)
    for i,ch in enumerate('ABC'):
        s=w(23,i); q=ap(t,s,.35)*f1
        if q>.01: txt(c,ch,640+i*320,190-8*abs(bt(t,i)),260,lc(ch),'ffffff',.22,q,.04*math.sin(t*3+i))
    if t>101.2:
        for j in range(26):
            s=101.45+j*.125; x=205+(j%13)*119; y=105 if j<13 else 238; q=back((t-s)/.3) if t>s else 0
            if q>.01: txt(c,chr(65+j),x,y-7*abs(math.sin(beatph(t)*pi/2+j*.5)),118,lc(chr(65+j)),'ffffff',.24,q)
PF=[p0,p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13,p14,p15,p16,p17,p18,p19,p20]
def frame(t,surf):
    c=C.Context(surf); X=camx(t); world(c,t,X)
    for i in range(21):
        d=(i-X)*1920
        if -2079<d<1919: c.save(); c.translate(d,0); c.rectangle(0,0,2080,1080); c.clip(); PF[i](c,t); c.restore()
    def title(a,b):
        q=show(a,b,t,.6)
        if q>.01:
            zs=[('A',LC[0]),('B',LC[1]),('C',LC[3])]; [txt(c,h,560+j*170,150-8*math.sin(t*3-j),230,k,'ffffff',.22,q) for j,(h,k) in enumerate(zs)]; txt(c,'Picnic',1250,165,200,'2f9e4f','ffffff',.2,q,.015*math.sin(t*3))
    title(.5,4.9); title(6.9,12.7)
    q=show(5.05,6.8,t,.35)
    if q>.01: txt(c,'G9 Kids!',900,200,250,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    q=ap(t,106.4,.6)
    if q>.01: txt(c,'Bye bye!',700,425,165,'ffd84a','2f6fd0',.2,q,.02*math.sin(t*4))
    q=ap(t,107.8,.5)
    if q>.01: txt(c,'G9 Kids!',1290,425,130,'ffffff','ff7a3d',.22,q,.015*math.sin(t*5))
    lyrics(c,t,L,until=106.3); logo_fade(c,t,DUR)
if __name__=='__main__': main(frame,sys.argv)
