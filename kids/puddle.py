from rainkit import *
DUR=111.9
L[0]=[['G',8.95,9.25],['Nine',9.27,9.62],['Kids!',9.65,10.3]]; L[1][0][1]=13.33
L[21][0][2]=106.0
W1=lambda i,j:L[i][j][1]
bp=lambda t:beatph(t)/2
hop=lambda t,a=14:a*abs(math.sin(bp(t)*pi))
sway=lambda t,a=.03:a*math.sin(bp(t)*pi)
G=880
# ---------------------------------------------------------------- 1 the roof
def pane(c,x,y,w,h,fn=None):
    box(c,x-14,y-14,w+28,h+28,20,'ffffff'); c.save(); rr(c,x,y,w,h,12); c.clip(); col(c,'ffdf94'); c.paint(); (fn and fn()); c.restore(); box(c,x-26,y+h+8,w+52,24,10,'ffffff')
def s_roof(c,t):
    sky(c,'7f9fd0','c3d8ee'); pcloud(c,(300+t*9)%2300-150,150,.8,'dfe8f5'); pcloud(c,(1500+t*7)%2300-150,120,.95,'eef3fa',t,3)
    hill(c,800,14,300,1,'74b872')
    for x,k in ((90,0),(1850,2)): tree(c,x,830,1.6,'4a9e63',k)
    o=sing(t) if 13.3<t<17 else 0
    box(c,420,430,1080,470,10,'ffe3bd'); [box(c,430+j*180,450+(j%2)*210,90,24,8,'f6cf9c') for j in range(6)]
    c.move_to(320,455); c.line_to(560,170); c.line_to(1360,170); c.line_to(1600,455); c.close_path(); col(c,'d9574a'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(26); c.stroke_preserve(); c.fill()
    c.save(); c.move_to(320,455); c.line_to(560,170); c.line_to(1360,170); c.line_to(1600,455); c.close_path(); c.clip(); c.set_line_width(7); col(c,'c04438')
    for r in range(5):
        for j in range(18): c.new_sub_path(); c.arc(300+j*80+(r%2)*40,190+r*62,40,0,pi)
    c.stroke(); c.restore(); box(c,300,452,1320,30,14,'7f94b8'); box(c,1560,470,30,400,12,'7f94b8')
    box(c,1180,90,96,130,8,'b9766a'); box(c,1168,78,120,28,10,'d99286')
    pane(c,560,560,270,230,lambda:(c.save(),c.translate(695,745-hop(t,7)),c.rotate(sway(t)),c.scale(1.35,1.35),h_cat(c,t,o),c.restore()))
    pane(c,1090,560,270,230,lambda:(c.save(),c.translate(1225,745-hop(t+.2,7)),c.rotate(-sway(t)),c.scale(1.35,1.35),h_duck(c,t,o),c.restore()))
    box(c,880,560,160,330,24,'3f8f9e'); circ(c,1012,730,10,'ffd84a'); circ(c,960,630,34,'ffdf94')
    hill(c,892,6,200,0,'62a862')
    # raindrops tapping the roof on the beat
    for k in range(10):
        x=380+k*128; b=beatph(t)+k*.5; n=int(b//2); u=(b%2)/2; x+=40*math.sin(n*2.3+k); ry=455-285*min(1,(x-320)/240 if x<960 else (1600-x)/240)+30+100*((k*37)%10)/10; ry=min(ry,430)
        if u<.7: drop(c,x,ry-560*(1-u/.7),17,DH[k%4])
        else:
            v=(u-.7)/.3; [drop(c,x+q*70*v,ry-50*math.sin(pi*v),9*(1-v*.6),'dff2ff') for q in (-1,-.4,.4,1)]
    for j,(w,xx) in enumerate(((0,640),(1,1040))):
        pop(c,t,L[1][w][1],('Pitter','patter')[j],'2f6fd0',xx,300,130,1.2)
# ---------------------------------------------------------------- 2 wet dog on the porch
def s_dog(c,t):
    sky(c,'f3cf9d','f8e2bf'); [box(c,-20,j*88,1960,80,8,('f6d6a6','f2cd98')[j%2]) for j in range(10)]
    box(c,1240,170,390,720,30,'ffffff'); box(c,1268,198,334,700,22,'3f8f9e'); box(c,1310,250,250,190,20,'ffe9ae'); circ(c,1556,570,16,'ffd84a')
    c.save(); rr(c,1310,250,250,190,20); c.clip(); c.translate(1435,410-hop(t,8)); c.scale(1.1,1.1); h_bear(c,t,sing(t)); c.restore()
    limb(c,300,0,300,120,8,'7a6a5a'); circ(c,300,170,70,'fff0b0'); ell(c,300,112,60,20,'5a6a88')
    box(c,-20,G-60,1960,300,0.1,'b98658'); [limb(c,-20,G-60+j*70,1940,G-60+j*70,5,'a0714a') for j in range(4)]
    box(c,390,G-24,980,74,34,'e8705f'); box(c,416,G-8,928,42,20,'ffb09f')
    # umbrella stand with umbrellas
    limb(c,150,G-20,190,G-330,16,'e8468a'); limb(c,215,G-20,200,G-300,16,'2f7bea'); box(c,110,G-170,150,190,20,'6f8fd8')
    sh=ez((t-18.7)/.3)*ez((20.75-t)/.4); w=W1(2,4); o=1.2*ez((t-w+.05)/.1)*ez((w+.75-t)/.3)
    puppy(c,880,G+16-hop(t,8)*(1-sh)-26*ez((t-w)/.12)*ez((w+.5-t)/.3),2.15,t,o,sh)
    for k in range(16):
        u=((t-18.8)*1.3+k*.37)%1; q=-1 if k%2 else 1
        if sh>.05: drop(c,880+q*(190+430*u),470-150*math.sin(pi*(.2+.6*u))*(1+.4*((k*3)%4))+160*u*u,17*sh*(1-u*.5),DH[k%4])
    for k in range(3): u=(t*.8+k/3)%1; (drop(c,(760,1000,880)[k],620+220*u,11*(1-u*.4)) if sh<.1 else 0)
    ell(c,880,G+34,250,18,'9fd6f2',0)if t>19 else 0
    pop(c,t,w-.02,'Woof!','a8683c',255,450,150,1.5)
# ---------------------------------------------------------------- 3 boots, coat, zip
def s_hall(c,t):
    c.set_source_rgb(*hx('bfe3e6')); c.paint(); [box(c,60+j*190,-10,86,720,0.1,'cbeaec') for j in range(11)]
    box(c,-20,690,1960,30,0.1,'ffffff'); box(c,-20,716,1960,500,0.1,'e2b07c'); [limb(c,-20,790+j*74,1940,790+j*74,5,'cf9a66') for j in range(4)]
    ell(c,900,G+20,620,64,'f4e2ff'); ell(c,900,G+20,560,50,'d9bdf2')
    box(c,300,190,420,30,12,'a8744a')
    for j,x in enumerate((370,510,650)): circ(c,x,226,14,'ffd84a')
    box(c,1330,140,330,330,20,'ffffff'); c.save(); rr(c,1350,160,290,290,12); c.clip(); sky(c,'86a6d6','c3d8ee',500); hill(c,400,10,60,0,'74b872'); rain(c,t,60,.9); c.restore(); box(c,1486,160,18,290,2,'ffffff'); box(c,1350,296,290,18,2,'ffffff')
    a,b,z=W1(3,0),W1(3,2),W1(3,4); o=sing(t); X=930
    pb=[back((t-a-.05-.42*i)/.42) for i in (0,1)]; lift=[60*math.sin(pi*cl((t-a+.12-.42*i)/.45)) for i in (0,1)]
    ck=ez((t-b)/.55); zk=.05+.95*ez((t-z-.05)/.95)
    # a coat waiting on the hook
    def loose(x,y,r):
        c.save(); c.translate(x,y); c.rotate(r); c.scale(1.9,1.9); c.move_to(-40,0); c.curve_to(-60,40,-74,80,-80,112); c.curve_to(-40,122,40,122,80,112); c.curve_to(74,80,60,40,40,0); c.close_path(); col(c,'3f7fe0'); c.fill(); [limb(c,q*44,18,q*88,82,32,'3f7fe0') for q in (-1,1)]; ell(c,0,2,44,14,'2f62b8'); [circ(c,p,r2,7,'bcd6ff') for p,r2 in ((-40,50),(40,50),(-24,88),(24,88),(56,96),(-56,96))]; c.restore()
    if ck<1: loose(510+(X-510)*ck,240+320*ck-150*math.sin(pi*ck),.25*math.sin(pi*ck))
    for i in (0,1):       # boots hop from the mat onto the feet
        if t<a+.05+.42*i: x=X+330+i*110; box(c,x-46,G-116-hop(t,8),92,112,24,'e8413c'); box(c,x-54,G-50-hop(t,8),124,52,24,'e8413c'); box(c,x-52,G-122-hop(t,8),104,26,12,'ff9d92')
    kid(c,X,G+10-hop(t,8),1.95,t,'cat',o,(-86,40-20*math.sin(t*4)) if t<b else 'd','d' if t<z else ((44,150-74*zk+6) if zk<.98 else 'u'),lift,sway(t),0,0,1 if ck>=1 else 0,1,zk,0,bk=[min(1,max(0,p)) if t>a+.05+.42*i else 0 for i,p in enumerate(pb)])
    kid(c,1590,G+16-hop(t+.2,8),1.6,t,'duck',o,'w' if t>24 else 'd','d',(0,0),-sway(t),-.6)
    puppy(c,250,G+30-hop(t+.1,6),1.35,t,0)
    pop(c,t,a,'Red boots!','e8413c',1010,170,130,1.5); pop(c,t,b,'Blue coat!','2f6fd0',980,170,130,1.5); pop(c,t,z,'Zip!','ff8a1f',1240,440,150,1.4)
# ---------------------------------------------------------------- 4 out to say hi, sky
def garden(c,t,far='8fb9d8'):
    sky(c,'86a6d6','cfe2f2'); hill(c,650,40,330,.6,'8fc79a'); 
    house(c,330,690,'ffe3bd','d9574a',1.0,1); tree(c,80,730,1.5,'4a9e63',2); tree(c,1540,720,1.4,'55ad6b',0); tree(c,1800,740,1.7,'4a9e63',1)
    hill(c,720,14,260,2,'74b872'); hill(c,812,10,340,.3,'62a862')
def s_out(c,t):
    garden(c,t); yy=235+10*math.sin(t*1.6); o=sing(t); hi=W1(4,5); sk=W1(4,6)
    pcloud(c,1010,yy,1.45,'f4f7fc',t,4,1.0 if hi+1.0<t<hi+2 else 0); pcloud(c,300+t*4,130,.7,'dfe8f5'); pcloud(c,1640,330,.55,'dfe8f5')
    c.move_to(560,1100); c.curve_to(640,900,380,800,330,690); c.line_to(400,690); c.curve_to(560,800,1300,860,1500,1100); c.close_path(); col(c,'e6cfa4'); c.fill()
    k=ez((t-25.7)/2.0); ph=t*9*(1-k)+0
    for x0,x1,y,s,kk in ((500,1330,G+4,1.62,'duck'),(430,960,G+24,1.8,'cat'),(380,590,G+4,1.62,'bear')):
        st=[34*max(0,math.sin(t*9+q*pi/2)) *(1 if k<.98 else 0) for q in (1,-1)]
        up=t>hi-.1; kid(c,x0+(x1-x0)*k,(730+(y-730)*k)-hop(t,10),(.55+(s-.55)*k),t,kk,o,'w' if up else 'd','w' if up and kk!='duck' else 'u' if up else 'd',st,sway(t),(-.0))
    puppy(c,250+20*k,G+30-hop(t+.1,12),1.25*max(.4,k),t,o*.7)
    rain(c,t,46,.7)
    pop(c,t,hi,'Hi!','2f6fd0',520,330,170,1.5); pop(c,t,hi+1.05,'Hello!','ff7a3d',1500,190,120,1.5) if t<30.4 else 0
# ---------------------------------------------------------------- 5 first chorus: the garden puddle
TA=[W1(5,0),W1(5,1),W1(5,2),W1(5,5)-.46]; SA=[W1(6,j) for j in range(3)]
def leafdrip(c,x,y,t,a,b,q=1):
    """drop with a face hangs from a leaf at a and falls at b"""
    limb(c,x-q*330,y-190,x-q*40,y-110,20,'8a6242'); ell(c,x-q*20,y-96,92,38,'4fae5a',q*.35); limb(c,x-q*80,y-116,x+q*40,y-76,5,'3b8f48')
    if t<b: s=ez((t-a+.4)/.4); yy=y; c.save(); c.translate(x+q*30,y-20+0); c.scale(s*1.15+.001,s*1.15+.001); drop(c,0,0,54); face(c,t,3,18,0,7.5,.0,'ff9ab0'); mouth(c,20,0,11); c.restore()
    else:
        u=(t-b)/.42; yy=y-20+(G-10-y)*u*u
        if u<1: c.save(); c.translate(x+q*30,yy); c.scale(1.15,1.15); drop(c,0,0,54); face(c,t,3,18,0,7.5,.8,'ff9ab0'); mouth(c,20,.9,11); c.restore()
        splash(c,x+q*30,G+6,t,b+.42,1.0,seed=3)
def s_ch1(c,t):
    garden(c,t); pcloud(c,900+t*6-180,140,1.0,'eef3fa',t,4); pcloud(c,480,250,.6,'dfe8f5')
    hd=39.0<t<42.7; o=sing(t); C1,C2=(330,1590)
    puddle(c,960,G+4,650,74,t)
    if hd or t>38.4:
        q=ez((t-38.4)/.5); c.save(); c.translate(0,-300*(1-q)); leafdrip(c,250,330,t,W1(7,0),W1(7,1),1); leafdrip(c,1650,330,t,W1(7,4),W1(7,5),-1); c.restore()
    mud=ez((t-36.3)/.4)*ez((40.2-t)/1.2); mt=36.15<t<38.6
    for i,(x,s,kk) in enumerate(((560,1.75,'bear'),(960,1.9,'cat'),(1360,1.75,'duck'))):
        h=jump(t,TA[:3],150)+jump(t,TA[3:],210,.48); st=[0,0]
        for j,w in enumerate(SA): st[j%2]=max(st[j%2],stomp(t,w)) if j<2 else st[0]; 
        st[0]=max(stomp(t,SA[0]),stomp(t,SA[2])); st[1]=stomp(t,SA[1]); hh=h or hop(t,8)
        if h>5: st=[2,14]
        la,ra='d','d'
        if h>5: la=ra='u'
        elif mt: la,ra=(-96,60),(96,60)
        elif hd: (la,ra)=((-120,50),'d') if t<W1(7,3) else ('d',(120,50))
        lk=(-1 if t<W1(7,3) else 1) if hd else 0
        kid(c,x,G+(24 if i==1 else 8)-hh,s,t,kk,o,la,ra,st,sway(t,.05 if mt else .03),lk,1 if any(0<t-q-.44<.12 for q in TA) else 0,mud=mud)
        for j,w in enumerate(TA[:3]): splash(c,x,G+20,t,w+.44,.85,seed=i*5+j)
        splash(c,x,G+20,t,TA[3]+.48,1.35,seed=i)
        for j,w in enumerate(SA): splash(c,x+(-1)**(j+1)*60,G+20,t,w,.95,seed=i+j*3,h='8fd3f7')
    rain(c,t,46,.7)
    for j,w in enumerate(TA[:3]): pop(c,t,w,'Jump!',('2f6fd0','e8413c','2f9e4f')[j],(230,1700,230)[j],(300,330,420)[j],130,.8)
    for j,w in enumerate(SA): pop(c,t,w,'Splash!',('2f7bea','2aa7c4','6a5ad6')[j],(245,1680,245)[j],(300,330,420)[j],112,.8)
    q=show(W1(7,1),W1(7,3),t,.3); (txt(c,'Drip drop!',560,250,100,'ffffff','2f7bea',.26,q) if q>.01 else 0)
    q=show(W1(7,5),42.75,t,.3); (txt(c,'Drip drop!',1330,250,100,'ffffff','2f7bea',.26,q) if q>.01 else 0)
# ---------------------------------------------------------------- 6 raindrops dance on umbrellas
def umb(c,x,y,s,h1,h2,rot=0): c.save(); c.translate(x,y); c.rotate(rot); umbrella(c,0,0,s,h1,h2); c.restore()
def s_dance1(c,t):
    sky(c,'6f8fd2','cfe0f6'); 
    for k in range(5): pcloud(c,(k*480+t*12)%2500-250,120+(k*53)%90,.62+.1*(k%3),'e6eefa')
    hill(c,840,12,300,1,'74b872'); hill(c,900,8,240,2,'62a862'); o=sing(t); ev=W1(8,2)
    P=((370,1.0,'bear','e8468a','ffd1e2'),(905,1.12,'cat','ff8a1f','ffe0b5'),(1450,1.0,'duck','2f9e8f','bff0e4'))
    for i,(x,s,kk,h1,h2) in enumerate(P):
        kid(c,x-10,G+44-hop(t+.1*i,8),1.18*s,t,kk,o*.8,'d',(108,40),(0,0),sway(t)); umb(c,x+118*s,G-120-hop(t+.1*i,8),.78*s,h1,h2,.05*math.sin(bp(t)*pi))
    n=0
    for i,(x,s,*_) in enumerate(P):
        for j in range(3):
            xx=x+118*s+(j-1)*142; up=abs(math.sin(bp(t)*pi+j*.5))*36; yy=G-120-468*s*.97*1.0+(96 if j!=1 else 12)+0
            dropman(c,xx+20*math.sin(bp(t)*pi),yy-hop(t,8)-up,.92,t,i+j,o,bp(t)*pi*2+j,0,.12*math.sin(bp(t)*pi)); n+=1
    q=ez((t-ev)/.8)
    for k in range(8):
        x=(95,640,1190,1840)[k%4]+8*math.sin(t+k); y=(600,850)[k//4]+16*math.sin(bp(t)*pi+k)
        dropman(c,x,y,.8*back(cl((t-ev-.08*k)/.5)) if t>ev else 0,t,k,o,bp(t)*pi*2+k,0,.25*math.sin(bp(t)*pi+k))
# ---------------------------------------------------------------- 7 little garden friends
PAN=[(0,0),(54.75,0),(55.85,1920),(59.0,1920),(60.1,3840),(200,3840)]
def pan(t):
    for (a,x),(b,y) in zip(PAN,PAN[1:]):
        if a<=t<=b: return x+(y-x)*ez((t-a)/(b-a))
    return 3840
def blade(c,x,y,h,w,k,t,q):
    sw=16*math.sin(t*1.3+x); c.move_to(x-w,y); c.curve_to(x-w,y-h*.5,x+sw*.4+q*20,y-h*.8,x+sw+q*70,y-h); c.curve_to(x+sw*.4+q*60,y-h*.6,x+w,y-h*.4,x+w,y); c.close_path(); col(c,k); c.fill()
def s_small(c,t):
    X=pan(t); sky(c,'9fd3c0','e2f5dc',900); o=sing(t)
    for k in range(int(X*.5//150)-1,int(X*.5//150)+15): r=random.Random(k*5); blade(c,k*150-X*.5+60*r.random(),900,420+260*r.random(),34,('8fd09a','a3dba6')[k%2],t,r.choice((-1,1)))
    for k in range(int(X*.75//330)-1,int(X*.75//330)+8):
        r=random.Random(k*9); x=k*330-X*.75+100*r.random(); h=420+160*r.random(); limb(c,x,900,x+10,900-h,16,'5db36a'); f=('ff9fc0','ffd45e','c9a7f2','ffffff')[k%4]; [ell(c,x+10+56*math.cos(j*1.047+.3),900-h+56*math.sin(j*1.047+.3),36,24,f,j*1.047+.3) for j in range(6)]; circ(c,x+10,900-h,28,'ffb52e' if f!='ffd45e' else 'ff8a5c')
    hill(c,800,8,300,X/300,'6cb85f'); 
    # snail on a long leaf
    x0=-X
    if x0>-1950:
        c.move_to(x0+100,830); c.curve_to(x0+500,700,x0+1300,700,x0+1800,850); c.curve_to(x0+1300,960,x0+500,950,x0+100,830); c.close_path(); col(c,'4aa85a'); c.fill(); c.move_to(x0+130,830); c.curve_to(x0+600,810,x0+1300,810,x0+1780,850); c.set_line_width(8); col(c,'78cc7f'); c.stroke()
        sx=x0+620+46*(t-50.0); ln=sx-430
        c.move_to(x0+350,806); c.line_to(sx-200,806); c.set_line_width(14); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'c8f0dc',.8); c.stroke()
        snail(c,sx,820,1.75,t,o)
        q=show(W1(9,3),55.0,t,.5); (txt(c,'s l o w . . .',x0+980,250,130,'ffffff','a850b4',.24,q) if q>.01 else 0)
    x0=1920-X
    if -1950<x0<1950:
        c.save(); c.rectangle(x0+60,730,1800,500); c.clip(); ell(c,x0+960,890,860,150,'5f9f6a'); ell(c,x0+960,892,840,138,'78c6ea'); c.restore()
        for k in range(5): u=(t*.5+k*.2)%1; c.save(); c.translate(x0+960+(k-2)*300,880+20*(k%2)); c.scale(1,.25); c.new_sub_path(); c.arc(0,0,20+90*u,0,2*pi); c.restore(); c.set_line_width(5); col(c,'ffffff',.8*(1-u)); c.stroke()
        for a,b,s in ((400,890,.7),(1500,870,.8),(960,868,1.5)): ell(c,x0+a,b,180*s,44*s,'3f9a55'); ell(c,x0+a,b-8*s,168*s,37*s,'5cc070')
        flower(c,x0+1500,870,'ffb3d0',1.6)
        ho=[W1(10,j) for j in (3,4,5)]; hh=jump(t,ho,90,.42); puff=max([ez((t-w)/.1)*ez((w+.38-t)/.2) for w in ho]+[0])
        c.save(); c.translate(x0+960,860-hh); c.scale(1.75*(1+.05*puff),1.75*(1+.03*puff)); frog(c,t,max(o*.8,1.1*puff)); c.restore()
        for j,w in enumerate(ho): pop(c,t,w,'Ho!','2f8f4a',x0+(520,960,1400)[j],(330,210,330)[j],170,1.3)
    x0=3840-X
    if x0<1950:
        c.move_to(x0+200,1000); c.curve_to(x0+400,790,x0+1500,790,x0+1720,1000); c.close_path(); col(c,'a9744e'); c.fill(); [circ(c,x0+500+j*110,850+24*(j%3),9,'8a5a3c') for j in range(9)]
        up=back((t-60.0)/.8) if t>60 else 0; worm(c,x0+900,840,1.75,t,o,max(0,min(1.08,up)))
        s=W1(11,3); q=show(s-.05,64.0,t,.35)
        if q>.01:
            c.save(); c.translate(x0+1370,360); c.scale(q,q); box(c,-300,-120,600,230,90,'ffffff'); c.move_to(-240,60); c.line_to(-350,150); c.line_to(-150,90); c.close_path(); col(c,'ffffff'); c.fill(); txt(c,'Lovely day!',0,-4,104,'e85f7d','ffffff',.05); c.restore()
    for k in range(int(X*1.15//210)-1,int(X*1.15//210)+12): blade(c,k*210-X*1.15,1120,190+60*((k*3)%4),30,('57a852','4a9a48')[k%2],t,1 if k%3 else -1)
    for k in range(9): r=random.Random(k); y=(r.random()+t*.22)%1; xx=1920*r.random(); xx=xx-900 if X>2500 and 1000<xx<1750 else xx; drop(c,xx,-60+900*y,20,'bfe6fa',.85)
# ---------------------------------------------------------------- 8 everybody come and play
def park(c,t):
    sky(c,'93b4e0','dcebf7'); pcloud(c,520+t*3,150,1.1,'f2f6fc',t,6); pcloud(c,1330+t*3,110,.7,'e2ebf6'); hill(c,640,30,280,2,'9ad0a0')
    [tree(c,x,700,1.1,h,k) for x,h,k in ((90,'5bb06f',0),(700,'4fa565',1),(1180,'5bb06f',0),(1840,'4fa565',2))]
    # slide
    limb(c,300,440,300,760,18,'e8a03c'); limb(c,390,440,390,760,18,'e8a03c'); [limb(c,300,500+j*56,390,500+j*56,12,'ffc65c') for j in range(5)]; box(c,280,420,140,26,10,'e8413c'); c.move_to(415,430); c.curve_to(520,560,560,740,690,750); c.set_line_width(44); col(c,'e8413c'); c.stroke(); c.move_to(415,424); c.curve_to(520,552,562,732,690,742); c.set_line_width(20); col(c,'ff8f80'); c.stroke()
    # swing
    limb(c,1400,390,1340,770,18,'5a7fd0'); limb(c,1700,390,1760,770,18,'5a7fd0'); limb(c,1390,390,1710,390,20,'5a7fd0'); a=.18*math.sin(t*1.6); x,y=1550+290*math.sin(a),395+290*math.cos(a); limb(c,1520,392,x-34,y,6,'7a6a5a'); limb(c,1580,392,x+34,y,6,'7a6a5a'); box(c,x-52,y-6,104,20,8,'ffb52e')
    hill(c,745,8,260,1,'7cc47a'); hill(c,815,8,300,2,'69b268')
def gang(t):
    return [(230,'puppy',1.3,8),(560,'bear',1.5,-2),(860,'frog',.82,16),(1130,'cat',1.6,6),(1460,'duck',1.5,-2)]
def s_come(c,t):
    park(c,t); o=sing(t); k=lambda d:ez((t-64.0-d)/1.7); puddle(c,960,G+20,760,60,t)
    be=t>65.5
    st=lambda f:[30*max(0,math.sin(t*9+q*pi/2))*(1 if f<.97 else 0) for q in (1,-1)]
    kid(c,2250-790*k(.0),G-10-hop(t,10),1.5,t,'duck',o,'w' if be else 'd','d',st(k(0)),sway(t),-.5)
    kid(c,960,G-34-hop(t,12),1.6,t,'cat',o,'w','w',(0,0),sway(t))
    kid(c,-300+860*k(.2),G-10-hop(t,10),1.5,t,'bear',o,'d','w' if be else 'd',st(k(.2)),sway(t),.5)
    puppy(c,-360+600*k(.5),G+14-hop(t,16),1.3,t,o*.7)
    fk=k(.4); c.save(); c.translate(2300-520*fk,G+20-(90*abs(math.sin(t*5)) if fk<.97 else hop(t,14))); c.scale(.82,.82); frog(c,t,o); c.restore()
    snail(c,700+14*(t-64),G+52,.85,t,o); worm(c,1220,G+50,.72,t,o,back(cl((t-64.4)/.7)))
    rain(c,t,34,.65)
# ---------------------------------------------------------------- 9 second chorus: the park puddle
TB=[W1(13,0),W1(13,1),W1(13,2),W1(13,5)-.46]; SB=[W1(14,j) for j in range(3)]
def s_ch2(c,t):
    park(c,t); puddle(c,960,G+20,860,74,t); o=sing(t); mud=ez((t-74.6)/.4)*ez((78.6-t)/1.4); mt=74.5<t<76.9
    who={'puppy':0,'bear':0,'frog':1,'cat':1,'duck':2}; here,there=W1(15,1),W1(15,5)
    for i,(x,k,s,dy) in enumerate(gang(t)):
        h=jump(t,[TB[who[k]]],210,.5)+jump(t,TB[3:],190,.48); tw=who[k]; sp=SB[tw]
        if sp-.38<t<sp: h=max(h,130*math.sin(pi*(t-sp+.38)/.38))
        hh=h or hop(t+.05*i,10); f=[2,14] if h>5 else [0,0]; y=G+dy-hh; r=sway(t,.06 if mt else .03)
        lk=0
        if 77.2<t<81: lk=-1 if t<W1(15,3) else 1
        if k=='puppy': puppy(c,x,y,s,t,o,.8*ez((t-74.6)/.2)*ez((75.7-t)/.3),True,r,mud)
        elif k=='frog':
            fx=x
            if t>76.9: # leaps here, then there
                a,b=here-.05,there-.05; fx=x; u=cl((t-a)/.5); v=cl((t-b)/.5); fx=860-110*ez(u)+330*ez(v)*0+110*ez(v); y=G+dy-hop(t,8)*(u in(0,1) and v in (0,1))-150*math.sin(pi*u)-150*math.sin(pi*v); h=max(math.sin(pi*u),math.sin(pi*v))*100
            c.save(); c.translate(fx,y); c.rotate(r); c.scale(s,s); frog(c,t,o,.5*cl(h/100)); c.restore()
        else: kid(c,x,y,s,t,k,o,'u' if h>5 or mt else ((-120,50) if lk<0 else 'd'),'u' if h>5 or mt else ((120,50) if lk>0 else 'd'),f,r,lk,mud=mud)
        splash(c,x,G+30,t,TB[tw]+.5,1.0,seed=i); splash(c,x,G+30,t,TB[3]+.48,1.2,seed=i+7); splash(c,x,G+30,t,sp,1.3,seed=i+3)
    snail(c,1750,G+44,.72,t,o); worm(c,1290,G+76,.55,t,o,1)if 0 else 0
    # little umbrellas on the grass drip on both sides
    for q,x0,a,b in ((0,330,W1(15,0),here),(1,1560,W1(15,4),there)):
        z=ez((t-76.7)/.5)*ez((81.3-t)/.4)
        if z>0:
            c.save(); c.translate(0,-420*(1-z)); pcloud(c,x0,330,.75,'dbe6f5',t,2+q,.6 if a<t<a+1.5 else 0); c.restore()
            for j in range(3):
                for w in (a,b):
                    u=(t-w-.12*j)/.75
                    if 0<u<1: drop(c,x0-90+j*90,380+(G-400)*u*u,22,DH[j])
                    splash(c,x0-90+j*90,G+20,t,w+.12*j+.75,.4,seed=j,n=8)
    q=show(here,W1(15,3),t,.3); (txt(c,'here!',660,335,105,'ffffff','2f7bea',.24,q) if q>.01 else 0)
    q=show(there,81.2,t,.3); (txt(c,'there!',1265,335,105,'ffffff','e8468a',.24,q) if q>.01 else 0)
    rain(c,t,34,.65)
    for j,w in enumerate(TB[:3]): pop(c,t,w,'Jump!',('e8413c','2f9e4f','8a5ad6')[j],(300,770,1230)[j],(175,350,250)[j],122,.85)
    for j,w in enumerate(SB): pop(c,t,w,'Splash!',('2aa7c4','2f7bea','6a5ad6')[j],(300,790,1200)[j],(175,350,200)[j],130,.85)
# ---------------------------------------------------------------- 10 raindrops in a ring
def s_ring(c,t):
    sky(c,'7c9ddb','d6e6f8'); hill(c,660,24,260,1,'9ad0a0'); [tree(c,x,720,1.2,h,k) for x,h,k in ((120,'5bb06f',1),(1790,'4fa565',0))]; hill(c,740,8,260,1,'7cc47a')
    puddle(c,960,790,840,130,t,'8accf2'); o=sing(t); ev=W1(16,2); A=[]
    for k in range(12): a=k*pi/6+t*.55; A.append((math.sin(a),k,a))
    A.sort(); mid=False
    for z,k,a in A:
        if z>0 and not mid:
            mid=True
            for x,s,kk in ((740,1.25,'bear'),(1180,1.25,'duck'),(960,1.35,'cat')): kid(c,x,815-hop(t,14),s,t,kk,o,(-70-20*math.sin(t*7),30),(70+20*math.sin(t*7),30),(0,0),sway(t,.05))
        dropman(c,960+780*math.cos(a),800+112*z-26*abs(math.sin(bp(t)*pi+k%2*pi/2)),1.0+.26*z,t,k,o,bp(t)*2*pi+k,0,.12*math.sin(bp(t)*pi))
    for k in range(9):
        x=150+k*200; y=190+70*((k*5)%3)+20*math.sin(bp(t)*pi+k); 
        if k==8: y=330
        dropman(c,x,y+60,.6*back(cl((t-ev-.07*k)/.5)) if t>ev else 0,t,k,o,bp(t)*pi*2+k,0,.3*math.sin(bp(t)*pi+k))
# ---------------------------------------------------------------- 11 the rainbow
RC=[('f0433f','Red',19,0),('ff8f1f',None,0,0),('ffd42e','yellow',19,2),('4cb848','green',19,3),('3f78e8','blue',19,5),('8a4fd0',None,0,0)]
def bow(c,t,cx,cy,r0,w):
    for k,(h,nm,l,j) in enumerate(RC):
        f=ez((t-90.0-.32*k)/2.0)
        if f<=0: continue
        g=0
        if nm: s=W1(l,j); g=ez((t-s+.05)/.15)*ez((s+.95-t)/.4)
        c.new_sub_path(); c.arc(cx,cy,r0-k*w,pi,pi+pi*f); c.set_line_width(w+1); c.set_line_cap(C.LINE_CAP_BUTT); col(c,h); c.stroke()
    for k,(h,nm,l,j) in enumerate(RC):
        if nm:
            s=W1(l,j); g=ez((t-s+.05)/.15)*ez((s+.95-t)/.4)
            if g>.01: c.new_sub_path(); c.arc(cx,cy,r0-k*w,pi,2*pi); c.set_line_width(w+22*g); col(c,h); c.stroke(); c.new_sub_path(); c.arc(cx,cy,r0-k*w,pi,2*pi); c.set_line_width(7*g); col(c,'ffffff',.8*g); c.stroke()
def meadow(c,t,d):
    sky(c,mh('93b4e0','5cbcf5',d),mh('dcebf7','e6f7ff',d))
    sunp(c,300,250+260*(1-ez((t-86.6)/2.2)),92,t,0)
    bow(c,t,960,830,690,44) if t<104.6 else None
def s_bow(c,t):
    d=ez((t-86.3)/2.5); o=sing(t); meadow(c,t,d)
    a=ez((t-86.4)/4.8)
    for x,y,s,q,sd in ((330,240,1.25,-1,1),(860,190,1.45,-1,2),(1330,220,1.35,1,3),(1750,330,1.1,1,None),(620,420,.9,-1,None),(1130,420,.95,1,None)):
        xx=x+q*a*(1500 if q<0 else 1350)*(1 if s>1 else 1.1); pcloud(c,xx+6*math.sin(t+x),y,s,mh('ccd8ea','ffffff',d),t,sd,o*.7 if t<89.3 else 0)
    hill(c,720,26,300,1,mh('7cc47a','8fd97e',d)); hill(c,810,10,330,2,mh('69b268','78c862',d))
    for k in range(12): r=random.Random(k+4); flower(c,60+k*160+40*r.random(),840+90*r.random(),('ffffff','ffb3cf','ffe27a','c9a7f2')[k%4],.9*ez((t-89-.1*k)/.6)+.01)
    look=85.6<t<89.4; me=W1(20,4); you=W1(20,6); me1=t>me-.1; yo=t>you-.1
    P=((600,1.5,'bear'),(960,1.62,'cat'),(1320,1.5,'duck'))
    for i,(x,s,k) in enumerate(P):
        la='d'; ra='d'
        if look: ra=(104,6) if i<2 else 'd'; la=(-104,6) if i==2 else 'd'
        elif 89.9<t<93.6: la=ra='u'
        elif 94<t<98: 
            w=[W1(19,j) for j in (0,2,3,5)]; n=sum(t>q for q in w); la='u' if n%2 else 'd'; ra='d' if n%2 else 'u'
        elif me1 and not yo: la,ra=(-24,96),(24,96)
        elif yo: la,ra=(-128,44),(128,44)
        kid(c,x,G+(20 if i==1 else 6)-hop(t+.08*i,10),s,t,k,o,la,ra,(0,0),sway(t),0)
    puppy(c,260,G+30-hop(t+.1,12),1.25,t,o*.7); c.save(); c.translate(1640,G+34-hop(t+.2,12)); c.scale(.78,.78); frog(c,t,o); c.restore()
    if t>me: [heart(c,960+(k-2)*170,560-150*((t-me)*.45+k*.21)%1*0+ (520-300*(((t-me)*.35+k*.21)%1))-440+140,24*math.sin(pi*(((t-me)*.35+k*.21)%1)),('ff6f91','ffb52e','4cb848','3f78e8','8a4fd0')[k]) for k in range(0)]
    rain(c,t,34,.65*(1-ez((t-85.8)/2)))
    for h,nm,l,j in RC:
        if nm:
            s=W1(l,j); i=('Red','yellow','green','blue').index(nm); q=show(s-.03,98.05,t,.3,.3)
            if q>.01: txt(c,nm.capitalize(),1745,(265,365,465,565)[i],82,h,'ffffff',.2,q)
# ---------------------------------------------------------------- 12 last splash and goodbye
def s_end(c,t):
    sky(c,'5cbcf5','e6f7ff'); sunp(c,250,190,86,t,0); 
    for k,(h,*_) in enumerate(RC): c.new_sub_path(); c.arc(960,860,800-k*40,pi,2*pi); c.set_line_width(41); col(c,h); c.stroke()
    pcloud(c,150,640,.9,'ffffff'); pcloud(c,1780,640,.9,'ffffff'); hill(c,720,20,300,0,'8fd97e'); hill(c,800,8,330,2,'78c862')
    puddle(c,960,G+20,880,78,t,'7fd0f5'); c.save(); c.translate(960,G+20); c.scale(1,.1); [ (c.new_sub_path(),c.arc(0,-260,700-k*52,.15*pi,.85*pi),c.set_line_width(50),col(c,h,.28),c.stroke()) for k,(h,*_) in enumerate(RC)]; c.restore()
    s=W1(21,0); o=max(sing(t) if t<106 else 0,0); bye=t>106.6
    for i,(x,k,sc,dy) in enumerate(gang(t)):
        h=jump(t,[s-.42],240,.5); hh=h or hop(t+.06*i,16 if not bye else 10); y=G+dy-hh
        if k=='puppy': puppy(c,x,y,sc,t,o,0,True,sway(t))
        elif k=='frog': c.save(); c.translate(x,y); c.scale(sc,sc); frog(c,t,o,.5*cl(h/100)); c.restore()
        else: kid(c,x,y,sc,t,k,o,'u' if h>5 or not bye else 'd','u' if h>5 else 'w' if bye else 'u',[2,14] if h>5 else [0,0],sway(t))
        splash(c,x,G+30,t,s+.08,1.5,seed=i,n=18)
    snail(c,1740,G+44,.74,t,o)
    q=show(s,106.4,t,.35); (txt(c,'Splash!',960,250,230,'ffffff','2f7bea',.2,q,.03*math.sin(t*5)) if q>.01 else 0)
    q=back((t-106.7)/.6) if t>106.7 else 0
    if q>.01: txt(c,'Bye bye!',960,200,210,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*4))
    q=back((t-107.3)/.6) if t>107.3 else 0
    if q>.01: txt(c,'G9 Kids',960,372,120,'ffffff','ff7a3d',.22,q)
SC=[(0,s_roof),(17.15,s_dog),(21.1,s_hall),(25.55,s_out),(30.05,s_ch1),(42.65,s_dance1),(49.2,s_small),(64.0,s_come),(68.35,s_ch2),(80.95,s_ring),(85.45,s_bow),(104.0,s_end)]
def frame(t,surf):
    c=C.Context(surf); i=max(k for k,(a,_) in enumerate(SC) if a<=t)
    if i+1<len(SC) and t>SC[i+1][0]-.4: SC[i][1](c,t); wipe(c,t,SC[i+1][0],lambda:SC[i+1][1](c,t))
    elif i and t<SC[i][0]+.4: SC[i-1][1](c,t); wipe(c,t,SC[i][0],lambda:SC[i][1](c,t))
    else: SC[i][1](c,t)
    for a,b in ((.15,8.7),(10.7,13.1)):
        q=show(a,b,t,.6)
        if q>.01: txt(c,'Puddle Jump',960,270,215,'ffd84a','2f6fd0',.2,q,.015*math.sin(t*3)); txt(c,'A rainy day song',960,425,92,'ffffff','2f6fd0',.24,q)
    q=show(8.92,10.6,t,.4)
    if q>.01: txt(c,'G9 Kids!',960,290,235,'ffd84a','ff5f4a',.2,q,.03*math.sin(t*6))
    lyrics(c,t,L,until=106.4); logo_fade(c,t,DUR)
if __name__=='__main__': main(frame,sys.argv)
