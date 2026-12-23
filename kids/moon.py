from moonkit import *
DUR=213.3
L[0]=[['G',14.05,14.5],['Nine',14.6,15.2],['Kids',15.3,16.6]]; L[1][0][1]=21.75
w=W_; Z=lambda t,a,d=1.2:ez((t-a)/d)
CC=['ffd77a','ff9fb8','8fc7f7','a5dca0','c5aaf2']
def valley(c,t,sleep=0):
    """patchwork hills with a little village"""
    hill(c,690,60,330,.6,'6f74c4','5a62b4')
    for k,(x,s) in enumerate(((250,.6),(520,.52),(1530,.55),(1790,.6))): c.save(); c.translate(x,690+(-14,8,2,-6)[k]); c.scale(s,s); house(c,0,0,('d9cdf5','f3d6e6','cfe0fb','e6daf7')[k],('7d6fc0','b8709f','5f7fc8','8f6bb8')[k],1,1); c.restore()
    if sleep:
        pass
    path=lambda:(c.move_to(-60,1200),[c.line_to(x,800-46*math.sin(x/300+2.2)-16*math.sin(x/130)) for x in range(-60,2000,24)],c.line_to(2000,1200),c.close_path())
    path(); col(c,'5f9f9a'); c.fill()
    for i in range(12):
        x=60+i*170; y=800-46*math.sin(x/300+2.2)-16*math.sin(x/130); grass(c,x,y+60+(i%3)*22,'4f8d8c',t,i)
    for i in range(7): flower(c,150+i*270,900+(i%2)*26,('c9b6ff','ffd0e2','fff0b8')[i%3],.8)
def scA(c,t):
    sky(c,t,'2d327e','5560ba','c99fd6'); up=ez((t-21.9)/8.5); y0=690-430*up; x0=960+250*math.sin(up*pi*.5)*0
    for k in range(4): cloudb(c,(k*560+140+t*7)%2300-190,(180,330,250,420)[k],.42+.08*(k%2),'b9bdf0','a5a9e6')
    # a ladder of little stars that the moon climbs
    la=ez((t-20.2)/2)*(1-ez((t-30.4)/1.6))
    if la>0:
        for k in range(6):
            yy=640-k*84; q=ez((t-20.2-.22*k)/.9)*la
            if q>.02: limb(c,1180-0-70*q,yy,1180+70*q,yy,9,'fff2b8'); star(c,1180-82,yy,17*q,'ffe27a',.1*math.sin(t+k)); star(c,1180+82,yy,17*q,'ffe27a',-.1*math.sin(t+k))
    hop_=abs(math.sin(up*pi*5))*14*(1 if .02<up<.98 else 0)
    if t<20.5: ym=700-36*ez((t-1)/3)
    else: ym=664-404*up-hop_
    moon(c,1180,ym,118,t,softsing(t) if t>21 else 0,shut=t<18.8)
    valley(c,t); pj(c,420,922,1.18,t,0,1 if 13.8<t<18.6 or 23<t<29 else 0)
def scB(c,t):
    sky(c,t,'2a2f78','4f5cb8','8f8fdc',seed=5); moon(c,300,250,118,t,softsing(t))
    X=[(700,430,1.0,w(2,0)),(1180,600,1.08,w(2,3)),(1590,380,.92,w(2,6))]
    for k,(x,y,s,s0) in enumerate(X):
        xx=x+(t-36)*11; yy=y+10*math.sin(t*.8+k*2); cloudb(c,xx,yy,s); q=ez((t-s0)/2.2); shut=q>.85
        c.save(); c.translate(xx-6*s,yy-22*s); c.scale(s*1.15,s*1.15); SHUT[0]=shut; face(c,t,k,34,-6,11,0,'ffb7c6'); SHUT[0]=False; mouth(c,26,0,16); c.restore()
        if q>.01:       # the quilt slides up like a bedtime blanket
            c.save(); c.translate(xx,yy); c.scale(s,s); top=34+190*(1-q)
            c.save(); c.rectangle(-260,-220,520,326+20); c.clip()
            P=lambda:(c.move_to(-206,top+16),c.curve_to(-120,top-14,120,top-14,206,top+16),c.curve_to(212,top+70,196,top+94,170,top+98),c.curve_to(60,top+122,-60,top+122,-170,top+98),c.curve_to(-200,top+94,-212,top+70,-206,top+16),c.close_path())
            quilt(c,P,-216,top-10,72,68,6,3,k); c.move_to(-206,top+16); c.curve_to(-120,top-14,120,top-14,206,top+16); c.set_line_width(20); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff'); c.stroke(); c.restore(); c.restore()
        if shut: zzz(c,xx+120*s,yy-120*s,t+k*.9,ez((q-.85)*7))
    for k in range(5): cloudb(c,(k*470+t*9)%2500-250,1010+(k%2)*40,.8,'aeb4f0','9ba2e4')
def scC(c,t):
    d=ez((t-46.6)/3); sky(c,t,mh('2a2f78','232762',d),mh('4f5cb8','3f4a9c',d),mh('8f8fdc','7276c4',d),seed=9)
    ST=[(720,230),(930,430),(1230,240),(1500,450),(780,620),(1210,660)]; tt=[w(3,0)+k*.62 for k in range(6)]
    mx=np.interp(t,[41,42,46],[300,320,340]); moon(c,mx,330,150,t,softsing(t))
    for k,((x,y),s0) in enumerate(zip(ST,tt)):
        low=ez((t-w(3,4)-.2*k)/1.0); y+=8*math.sin(t*.9+k); b=1-.62*low; kiss=ez((t-s0)/.5)
        glow(c,x,y,190,'fff0a0',.5*b); star(c,x,y,70*(1+.1*math.sin(pi*cl((t-s0)/.8))),mh('b9a8c8','ffe27a',b),.07*math.sin(t*.8+k))
        c.save(); c.translate(x,y+4); c.scale(.86,.86); SHUT[0]=low>.6; face(c,t,k,22,-2,8,0,'ffab8a'); SHUT[0]=False; mouth(c,20,0,11); c.restore()
        u=(t-s0)/2.4
        if 0<u<1: heart(c,x+46+20*u,y-54-90*u,1.5*back(u*4)*(1-u*.3),'ff8fb0',1-ez((u-.6)/.4)); ell(c,x-38,y+20,0.1,0.1,'ff8fb0')
        if 0<t-s0-.0<.9: 
            v=cl((t-s0+.0)/.9)
        v=(t-s0+.75)/.75
        if 0<v<1: xx=mx+110+(x-46-mx-110)*ez(v); yy=330+(y-330)*ez(v)-60*math.sin(pi*v); heart(c,xx,yy,.8+.4*v,'ffb3c8')
    for k in range(5): cloudb(c,(k*470+100+t*8)%2500-250,1000+(k%2)*46,.8,'9aa1e6','888fd8')
def scD(c,t):
    sky(c,t,'2d3380','5562bc','a59ce0',seed=12); moon(c,1560,210,96,t,0,cap=True); hill(c,700,50,300,1.1,'6a78c0','5c69b4'); hill(c,820,34,420,.3,'5fa59b','4d8c8c')
    slow=1-.55*ez((t-w(4,5))/2); ph=t*.9
    bx,by=430+30*math.sin(t*.6),420+18*math.sin(t*.9); bl=ez((t-w(4,3))/.8)
    # wind: a soft swirl with a face
    for k in range(5):
        y=360+k*62; u0=.0; al=bl*(.75-.1*k)
        if al>0:
            c.new_path()
            for i in range(41):
                q=i/40; x=bx+170+q*1050; yy=y+26*math.sin(q*7-ph*1.6+k)+ (40*q)
                c.line_to(x,yy)
            c.set_line_width(13-k); c.set_line_cap(C.LINE_CAP_ROUND); c.set_dash([260,170],-(t*110*slow+k*90)); g=C.LinearGradient(bx+150,0,bx+1230,0); g.add_color_stop_rgba(0,1,1,1,al); g.add_color_stop_rgba(1,1,1,1,0); c.set_source(g); c.stroke(); c.set_dash([])
    c.save(); c.translate(bx,by); c.scale(1.25,1.25)
    for q in range(3): c.new_sub_path(); c.arc(-120-18*q,-20+44*q,40+6*q,.55*pi,1.9*pi); c.set_line_width(20); col(c,'c9dcff'); c.stroke()
    for dx,dy,r in ((-70,10,66),(-10,-44,76),(56,0,78),(-10,42,66)): circ(c,dx,dy,r,'dcebff')
    c.translate(28,-6); SHUT[0]=bl>.3; face(c,t,2,32,-10,10,0,'ffb7c6'); SHUT[0]=False
    if bl>.2: ell(c,16,30,12+2*math.sin(t*2),13+2*math.sin(t*2),'7f94d8')
    else: mouth(c,26,softsing(t)*.7,14)
    c.restore()
    if t<w(4,3)+.2:
        q=show(w(4,0),w(4,3)+.1,t,.7,.6); 
        if q>.01: txt(c,'Shhh...',960,330,130,'ffffff','5b7be0',.2,q)
    for k in range(9):
        x=760+k*128; y=905+(k*53)%70; lean=(.1+.24*bl*slow)+.05*math.sin(ph*1.5+k); hgt=170+(k*37)%60; tx=x+hgt*math.sin(lean); ty=y-hgt*math.cos(lean)
        c.move_to(x,y); c.curve_to(x,y-hgt*.5,tx-20*lean,ty+40,tx,ty); c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'6fb98f'); c.stroke()
        for j in range(12): a=j*pi/6; limb(c,tx,ty,tx+30*math.cos(a),ty+30*math.sin(a),3,'eef2ff'); circ(c,tx+32*math.cos(a),ty+32*math.sin(a),6,'ffffff')
        circ(c,tx,ty,9,'d8c79a')
    for k in range(16):
        u=((t-w(4,3))*.085*slow+k/16)%1; a=bl*math.sin(pi*u)
        if a>.03: x=800+k*52+760*u; y=760-330*u+30*math.sin(u*8+k); c.save(); c.translate(x,y); c.rotate(.3*math.sin(t+k)); limb(c,0,0,0,22,2.5,'eef2ff'); [limb(c,0,0,13*math.sin(q),-13*math.cos(q),2.5,'ffffff') for q in (-.9,-.45,0,.45,.9)]; c.restore()
    for i in range(8): grass(c,90+i*85,930+(i%3)*24,'4a8a86',t,i)
def camp(c,t):
    hill(c,680,56,340,2.0,'6a72c2','5a64b4'); hill(c,800,26,500,.9,'5c9f98','4a8789')
    for i in range(10): grass(c,100+i*200,930+(i%3)*22,'4a8a86',t,i)
def tent(c,x,y,s):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-290,0); c.line_to(0,-400); c.line_to(290,0); c.close_path(); col(c,'f2a65e'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(26); c.stroke_preserve(); c.fill()
    c.move_to(-150,8); c.curve_to(-60,-120,-30,-240,0,-330); c.curve_to(30,-240,60,-120,150,8); c.close_path(); col(c,'ffe2a6'); c.fill()
    for q in (-1,1): c.move_to(0,-330); c.curve_to(q*30,-240,q*60,-120,q*150,8); c.line_to(q*196,8); c.curve_to(q*120,-70,q*70,-200,0,-330); c.close_path(); col(c,'d98945'); c.fill()
    for k in range(5): star(c,(-190,-120,130,205,-60)[k],(-60,-170,-150,-50,-300)[k]*.98,13,'ffe9b8')
    c.restore()
def scE(c,t):
    sky(c,t,'2b3180','505dba','a79ee2',seed=20); o=softsing(t); mx,my=960,235
    bm=ez((t-w(5,1)+.8)/1.6)*(1-.55*ez((t-w(6,0)+1)/2))
    if bm>0:       # the moonbeam
        g=C.LinearGradient(mx,my,1420,820); g.add_color_stop_rgba(0,1,.96,.7,.62*bm); g.add_color_stop_rgba(1,1,.96,.7,.10*bm); c.move_to(mx-40,my+60); c.line_to(1130,900); c.line_to(1760,860); c.line_to(mx+60,my+20); c.close_path(); c.set_source(g); 
    camp_=None
    c.new_path() if bm<=0 else c.fill()
    moon(c,mx,my,112,t,o*.8 if t<w(5,2)+1 else 0,shut=t>w(8,0)); camp(c,t)
    tent(c,330,880,1.05); lantern(c,650,930,1.0,t)
    sh=t>w(5,4)+1.0; sleepytree(c,1440,900,1.12,t,sh); 
    if sh: zzz(c,1590,420,t,ez((t-w(5,4)-1)/1.5))
    if bm>0: 
        for k in range(14): r=random.Random(k); u=(t*.07+r.random())%1; circ(c,mx+(470+260*(r.random()-.5))*u*1.05+20*math.sin(t+k),my+120+660*u,4.5*math.sin(pi*u)*bm+.1,'fff6cc')
    you=w(6,0)-.3<t<w(6,2)+.4; me=t>w(6,3)-.2
    pj(c,960,922,1.36,t,o,1 if t<w(5,4)+1.6 and not you else 0,1 if me else 0,1 if you else 0,shut=t>w(6,4)+.5,rot=.02*math.sin(t*1.1))
    if you:
        q=show(w(6,1)-.15,w(6,2)+.6,t,.6,.5)
        if q>.01: heart(c,1150,690-20*math.sin(t*1.5),3*q,'ff9fbc'); txt(c,'you',1150,690-20*math.sin(t*1.5),40,'ffffff','e8708a',.12,q)
    if me:
        q=show(w(6,4)-.1,84.6,t,.6,.5)
        if q>.01: heart(c,1150,690-14*math.sin(t*1.5),3*q,'ffc25a'); txt(c,'me',1150,690-14*math.sin(t*1.5),44,'ffffff','d9913a',.12,q)
def toy(c,k,x,y,s,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if k==0:
        circ(c,0,0,58,'f0626b')
        for j in range(3): c.save(); c.rotate(j*2*pi/3); c.move_to(0,0); c.arc(0,0,58,-pi/2,-pi/2+pi/3); c.close_path(); col(c,'ffffff' if j else 'ffd77a'); c.fill(); c.restore()
        circ(c,0,0,13,'ffffff')
    elif k==1: box(c,-52,-52,104,104,16,'6fb2f2'); box(c,-38,-38,76,76,10,'d9ecff'); txt(c,'A',0,2,74,'2f6fd0','ffffff',.02)
    elif k==2:
        c.move_to(-70,18); c.line_to(70,18); c.line_to(44,56); c.line_to(-44,56); c.close_path(); col(c,'8a6bd0'); c.fill(); limb(c,0,18,0,-66,8,'8a5a3c'); c.move_to(6,-64); c.line_to(6,6); c.line_to(58,6); c.close_path(); col(c,'ffd77a'); c.fill(); c.move_to(-6,-46); c.line_to(-6,6); c.line_to(-46,6); c.close_path(); col(c,'ff9fb8'); c.fill()
    else: star(c,0,0,48,'ffd24a'); limb(c,0,0,0,1,1,'ffd24a')
    c.restore()
def scF(c,t):
    # inside the tent: warm canvas, rug, toy chest
    g=C.LinearGradient(0,0,0,900); g.add_color_stop_rgb(0,*hx('b0714f')); g.add_color_stop_rgb(1,*hx('f0b87a')); c.set_source(g); c.paint()
    c.set_line_width(7); col(c,'c98a5c',.55); [ (c.move_to(960,-420),c.line_to(-900+k*465,800)) for k in range(9)]; c.stroke()
    c.move_to(660,770); c.curve_to(800,560,900,300,960,130); c.curve_to(1020,300,1120,560,1260,770); c.close_path(); c.save(); c.clip(); sky(c,t,'2a2f78','4f5cb8','a79ee2',seed=31); hill(c,700,20,200,1,'5a64b4'); moon(c,960,430,74,t,0); c.restore()
    c.move_to(660,770); c.curve_to(800,560,900,300,960,130); c.curve_to(1020,300,1120,560,1260,770); c.set_line_width(20); col(c,'d98945'); c.stroke()
    col(c,'a5684a'); c.rectangle(0,760,1920,330); c.fill(); ell(c,960,905,820,120,'8a7bd6'); ell(c,960,905,760,104,'a99bea'); ell(c,960,905,560,72,'8a7bd6')
    for k in range(11):       # fairy lights
        x=k*192; y=110+60*math.sin(pi*((k%4)/4)); glow(c,x,y,70,'ffe39a',.5+.12*math.sin(t*.9+k)); circ(c,x,y,13,CC[k%5])
    # chest at the right, lid closes on "away"
    cx,cy=1390,900; op=1-ez((t-w(7,5)-.2)/1.4); 
    if op>0.02: c.save(); c.translate(cx-190,cy-190); c.rotate(-1.15*op); box(c,0,-66,380,72,24,'e0708c'); c.restore()
    if op>.3: box(c,cx-180,cy-206,360,40,10,'7a4a5c')
    T0=[w(7,0),w(7,2),w(7,3),w(7,4)]; P0=[(610,860),(1110,875),(790,880),(960,850)]
    for k,(s0,(x,y)) in enumerate(zip(T0,P0)):
        u=ez((t-s0)/1.9)
        if u<1: toy(c,k,x+(cx-60+40*k-x)*u,y+(cy-150-y)*u-330*math.sin(pi*u)*(1-.15*u),1.0-.2*u,.9*u)
    box(c,cx-190,cy-190,380,200,22,'f08aa2'); box(c,cx-190,cy-190,380,26,12,'e0708c'); star(c,cx,cy-84,40,'ffe27a'); [box(c,cx+q*130-12,cy-190,24,200,6,'d9607e') for q in (-1,1)]
    if op<=.02: box(c,cx-198,cy-250,396,72,26,'e0708c'); box(c,cx-24,cy-200,48,40,10,'ffd77a')
    elif op<.98: pass
    pj(c,400,935,1.42,t,softsing(t),0,0,1 if t<w(7,5) else 0,rot=.02*math.sin(t))
def bed(c,x,y,s,t,heads,seed=0,wd=560):
    """friends tucked in; y=foot of the blanket"""
    c.save(); c.translate(x,y); c.scale(s,s); n=len(heads); br=1+.012*math.sin(t*1.2)
    for i in range(n): xx=(i-(n-1)/2)*230; box(c,xx-118,-330,236,130,54,'ffffff'); box(c,xx-104,-318,208,104,44,'eceefd')
    for i,f in enumerate(heads): xx=(i-(n-1)/2)*230; c.save(); c.translate(xx,-262+2*math.sin(t*1.2+i*.4)); f(); c.restore()
    P=lambda:(c.move_to(-wd/2,-150),c.curve_to(-wd/2+30,-222*br,wd/2-30,-222*br,wd/2,-150),c.line_to(wd/2+26,0),c.curve_to(wd/4,26,-wd/4,26,-wd/2-26,0),c.close_path())
    quilt(c,P,-wd/2-40,-226,(wd+80)/8,64,8,5,seed); c.move_to(-wd/2,-150); c.curve_to(-wd/2+30,-222*br,wd/2-30,-222*br,wd/2,-150); c.set_line_width(28); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff'); c.stroke(); c.restore()
def bh(c,t): SHUT[0]=True; bear(c,t,0,True); nightcap(c,-4,-52,.96,'e8708a',1,t); SHUT[0]=False
def dh(c,t): SHUT[0]=True; duck(c,t,0,True); nightcap(c,-2,-50,.8,'6fc2a8',1,t); SHUT[0]=False
def bubble(c,x,y,s,fn,tail):
    if s<=.02: return
    c.save(); c.translate(x,y); c.scale(s,s)
    for dx,dy,r in ((-190,10,120),(190,10,120),(-90,-90,130),(90,-90,130),(-90,80,120),(90,80,120),(0,0,170)): circ(c,dx,dy,r,'ffffff')
    c.save(); c.arc(0,0,1,0,.01); c.new_path(); fn(); c.restore(); c.restore()
    for k,(u,r) in enumerate(((.42,30),(.68,20),(.88,12))): circ(c,x+(tail[0]-x)*u,y+(tail[1]-y)*u,r*s,'ffffff')
def scG(c,t):
    sky(c,t,'2a2f78','4a57b0','9c93d8',seed=25); moon(c,280,220,104,t,softsing(t),shut=t>104); camp(c,t); sleepytree(c,1730,900,1.0,t,True); lantern(c,1330,930,.9,t)
    bed(c,640,950,1.25,t,[lambda:bh(c,t)],2,430); zz=ez((t-96)/1.5); zzz(c,760,560,t,zz)
    q=back((t-w(8,0)-.3)/1.6)*ez((112.4-t)/1.2)
    def dream():
        k=min(2,int(max(0,(t-95.8))/5.6)); 
        for j in range(3):
            a=ez((t-95.8-5.6*j)/1.2)*(1-ez((t-95.8-5.6*(j+1)+.6)/1.2) if j<2 else 1)
            if a<=.02: continue
            c.save(); c.scale(.6+.4*a,.6+.4*a)
            if j==0:
                c.save(); c.translate(0,30+8*math.sin(t*1.3)); c.rotate(.05*math.sin(t*1.1)); c.scale(1.7*a,1.7*a); toy(c,2,0,0,1.15); c.restore(); [ell(c,q2*90,130,60*a,9,'8fc7f7') for q2 in (-1,0,1)]
            elif j==1:
                c.save(); c.translate(20*math.sin(t*.8),-30+12*math.sin(t*1.1)); c.rotate(.25); c.scale(a,a); c.move_to(0,-90); c.line_to(66,0); c.line_to(0,110); c.line_to(-66,0); c.close_path(); col(c,'ff9fb8'); c.fill(); c.move_to(0,-90); c.line_to(66,0); c.line_to(-66,0); c.close_path(); col(c,'ffd77a'); c.fill(); c.move_to(0,110); c.curve_to(40,140,-30,160,10,200); c.set_line_width(6); col(c,'8a7bd6'); c.stroke(); c.restore()
            else:
                for m,h in enumerate(('ff8f9f','ffc27a','ffe27a','9fdca0','8fc7f7','c5aaf2')): c.new_sub_path(); c.arc(0,90,(190-m*20)*a+.1,pi,2*pi); c.set_line_width(21*a); c.set_line_cap(C.LINE_CAP_BUTT); col(c,h); c.stroke()
                for q2 in (-1,1): cloudb(c,q2*150,100,.36*a,'e4ecff','d0dcf8')
            c.restore()
    bubble(c,1130,330,1.0*max(0,q),dream,(745,600))
    for k in range(9): firefly(c,(130,420,900,1080,1250,1480,1580,1820,960)[k],(760,640,700,820,720,640,800,700,900)[k],t,k)
def straws(c,x0,x1,y,n,seed,h=('f2cf6a','e3b64a','ffe08e')):
    r=random.Random(seed)
    for k in range(n): x=x0+(x1-x0)*r.random(); a=-.5+1.0*r.random(); l=60+60*r.random(); yy=y-14+34*r.random(); limb(c,x,yy,x+l*math.cos(a)*(1 if r.random()>.5 else -1),yy-l*.45*abs(math.sin(a))-8,7,h[k%3])
def scH(c,t):
    # a small hay shed open to the night
    c.set_source_rgb(*hx('8d6a86')); c.paint(); c.set_line_width(6); col(c,'7b5a78'); [(c.move_to(k*128,0),c.line_to(k*128,900)) for k in range(16)]; c.stroke()
    c.save(); rr(c,1150,90,560,470,40); c.clip(); sky(c,t,'2a2f78','4f5cb8','a79ee2',seed=33); moon(c,1430,300,110,t,softsing(t)); c.restore(); rr(c,1150,90,560,470,40); c.set_line_width(28); col(c,'c79a72'); c.stroke()
    g=C.LinearGradient(1300,300,700,900); g.add_color_stop_rgba(0,1,.95,.7,.38); g.add_color_stop_rgba(1,1,.95,.7,0); c.move_to(1170,130); c.line_to(1170,545); c.line_to(900,960); c.line_to(160,900); c.close_path(); c.set_source(g); c.fill()
    c.rectangle(0,850,1920,300); col(c,'a87f6a'); c.fill()
    lantern(c,280,250,1.0,t); limb(c,280,0,280,130,6,'5a5480')
    ell(c,790,880,500,130,'d9ab48'); ell(c,790,850,470,120,'f2cf6a'); straws(c,350,1210,800,60,3)
    b=1+.014*math.sin(t*1.3); c.save(); c.translate(800,815); c.scale(1.5,1.5*b); F='cdbcf5'; cur=ez((t-w(9,2)+.2)/1.6)
    circ(c,190,-46,34,'ffffff'); ell(c,60,-70,150,92,F); ell(c,120,-22,70,34,'bca9ec'); 
    c.save(); c.translate(-86,-150+76*cur); c.rotate(-.10*cur); 
    for s_ in (0,1): ell(c,70+14*s_-40*(1-cur)*(1),-40-26*s_-30*(1-cur),72,20,F,-.1-.35*s_-.9*(1-cur)); ell(c,72+14*s_-40*(1-cur),-40-26*s_-30*(1-cur),52,9,'ffc9dd',-.1-.35*s_-.9*(1-cur))
    SHUT[0]=t>w(9,3); circ(c,0,0,72,F); face(c,t,3,28,-2,10,0); ell(c,0,17,9,6,'e8628a'); mouth(c,32,0,12); SHUT[0]=False; c.restore()
    ell(c,-60,-8,40,18,F); c.restore()
    straws(c,330,1240,900,90,8); 
    if t>w(9,3): zzz(c,820,560,t,ez((t-w(9,3))/1.5))
    for k in range(3): firefly(c,(1240,1560,420)[k],(660,700,560)[k],t,k)
def scI(c,t):
    sky(c,t,'2b3180','4f5cba','9f97de',seed=40); moon(c,330,250,112,t,0); 
    c.move_to(1980,640); c.curve_to(1500,560,1100,700,560,650); c.curve_to(1000,760,1500,690,1980,800); c.close_path(); col(c,'80604f'); c.fill()
    for x,y,r in ((1700,150,190),(1880,330,220),(1560,40,150),(1840,900,180),(1700,980,150)): circ(c,x,y,r,'4f9d86')
    for x,y,r in ((1660,120,120),(1880,280,130),(1840,900,110)): circ(c,x,y,r,'5fb296')
    for k in range(7): ell(c,640+k*70,(672,640,690,660,700,668,710)[k],34,16,'5fb296',(-.5,.5)[k%2])
    q=ez((t-w(10,2))/2.8); sh=t>w(10,5)-.2; sp=1-q; nx,ny=1120,640
    ell(c,nx,ny+18,230,82,'9a6f4c')
    b=1+.012*math.sin(t*1.3); c.save(); c.translate(nx,ny-90); c.scale(1.5,1.5*b); B,D='7fc4f5','5aa6e2'
    ell(c,-116,34,64,17,D,.35); circ(c,0,0,96,B); ell(c,0,36,62,54,'e6f5ff')
    for s_ in (-1,1):
        fl=.12*math.sin(t*5)*sp; c.save(); c.translate(s_*78,6); c.rotate(-s_*(1.35*sp+.1+fl)); ell(c,0,44,32,58,D); [ell(c,(j-1)*16,84,11,20,'4a93cf') for j in range(3)]; c.restore()
    for j in (-1,0,1): limb(c,j*4,-90,j*16,-124,8,B)
    SHUT[0]=sh; face(c,t,5,34,-24,11,0,'ffa9b8'); SHUT[0]=False; oo=softsing(t)*sp
    if oo>.15: ell(c,0,8+6*oo,14,6+10*oo,'d9731a')
    c.move_to(-18,-6); c.line_to(18,-6); c.line_to(0,14); c.close_path(); col(c,'ffb03a'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(6); c.stroke_preserve(); c.fill(); c.restore()
    c.save(); c.new_path(); c.move_to(nx-236,ny+2); c.curve_to(nx-120,ny+60,nx+120,ny+60,nx+236,ny+2); c.curve_to(nx+200,ny+130,nx-200,ny+130,nx-236,ny+2); c.close_path(); col(c,'b98a5e'); c.fill(); r=random.Random(2)
    for k in range(38): x=nx-190+380*r.random(); limb(c,x,ny+44+44*r.random(),x+50,ny+38+44*r.random(),6,('a87848','cfa273','d9b184')[k%3])
    c.restore()
    for k in range(5):   # her songs come home, folded into the nest
        a0=k*1.25; x0=nx+330*math.cos(a0+.4+t*.12)*1.25; y0=ny-330+130*math.sin(a0+t*.16); u=ez((t-w(10,2)-.75*k)/2.0); x=x0+(nx-60+30*k-x0)*u; y=y0+(ny-10-y0)*u; s=1.25*(1-.75*u)*(1-ez((u-.85)/.15))*ez((t-122.6-.2*k)/1)
        if s>.03: c.save(); c.translate(x,y); c.scale(s,s); h=CC[k]; ell(c,0,0,22,16,h,-.4); limb(c,18,-4,18,-76,8,h); limb(c,18,-76,46,-58,11,h); c.restore()
    if sh: zzz(c,1260,410,t,ez((t-w(10,5))/1.5))
def fishy(c,x,y,s,t,h,h2,shut,k):
    c.save(); c.translate(x,y); c.rotate(.03*math.sin(t*.9+k)); c.scale(s,s); wg=.18*math.sin(t*(1.1 if shut else 2.2)+k)
    c.save(); c.translate(-78,0); c.rotate(wg); c.move_to(14,0); c.curve_to(-30,-20,-56,-62,-80,-54); c.curve_to(-66,-20,-66,20,-80,54); c.curve_to(-56,62,-30,20,14,0); c.close_path(); col(c,h2); c.fill(); c.restore()
    c.move_to(-30,-58); c.curve_to(-6,-104,44,-92,40,-52); c.close_path(); col(c,h2); c.fill(); ell(c,0,0,104,66,h); ell(c,4,28,76,32,'ffffff'); c.save(); ell(c,4,24,78,32,h); c.restore()
    for j in range(3): c.new_sub_path(); c.arc(-46+j*24,0,17,-.4*pi,.4*pi); c.set_line_width(5); col(c,h2); c.stroke()
    if shut: lids(c,58,-12,15,w=6)
    else: circ(c,58,-12,13,'2b2140'); circ(c,62,-17,4.6,'ffffff')
    ell(c,48,14,13,8,'ffa3b0'); c.new_sub_path(); c.arc(82,12,11,.25*pi,.95*pi); c.set_line_width(5); col(c,'2b2140'); c.stroke(); c.save(); c.translate(-6,20); c.rotate(.4+wg); ell(c,-14,8,28,14,h2); c.restore(); c.restore()
def scJ(c,t):
    g=C.LinearGradient(0,0,0,1080); [g.add_color_stop_rgb(p,*hx(h)) for p,h in ((0,'b9d3f2'),(.35,'6f9bdc'),(1,'3a56a8'))]; c.set_source(g); c.paint()
    for k in range(6):
        x=180+k*320+24*math.sin(t*.35+k); c.move_to(x,-10); c.line_to(x+110,-10); c.line_to(x-60,960); c.line_to(x-280,960); c.close_path(); q=C.LinearGradient(0,0,0,960); q.add_color_stop_rgba(0,1,1,1,.32); q.add_color_stop_rgba(1,1,1,1,0); c.set_source(q); c.fill()
    glow(c,960,-40,520,'fff6d0',.6); circ(c,960+6*math.sin(t),10,92,'fff3c4')
    c.move_to(-20,1100); [c.line_to(x,900+22*math.sin(x/190)) for x in range(-20,1960,30)]; c.line_to(1960,1100); c.close_path(); col(c,'8f9fd8'); c.fill()
    for x,h,cc in ((120,300,'5fb8a8'),(210,220,'78cdb8'),(1700,320,'5fb8a8'),(1800,240,'78cdb8'),(1600,180,'78cdb8')):
        c.move_to(x,930); [c.line_to(x+26*math.sin(j/3+t*.7+x),930-h*j/12) for j in range(13)]; c.set_line_width(26); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_join(C.LINE_JOIN_ROUND); col(c,cc); c.stroke()
    for x,r in ((420,60),(500,38),(1390,54)): ell(c,x,920,r*1.3,r*.7,'a9b4e6')
    F=[(520,390,1.25,'ff9f6b','f07f4a',w(11,1)),(1010,570,1.5,'ffd76a','f0b83a',w(11,2)+.3),(1480,380,1.15,'ff9fc4','ec7aa8',w(11,3)+.4)]
    for k,(x,y,s,h,h2,s0) in enumerate(F):
        sh=t>s0; d=ez((t-s0)/4); fishy(c,x+26*math.sin(t*.4+k)*(1-.6*d),y+60*d+12*math.sin(t*.8+k),s,t,h,h2,sh,k)
        if sh: zzz(c,x+110*s,y-60+60*d,t+k,ez((t-s0)/1.5),2)
    for k in range(12): r=random.Random(k); u=(t*.06+r.random())%1; x=140+1640*r.random()+16*math.sin(t+k); c.new_sub_path(); c.arc(x,950-960*u,8+9*r.random(),0,2*pi); c.set_line_width(4); col(c,'ffffff',.6*math.sin(pi*u)); c.stroke()
def scK(c,t):
    sky(c,t,'2a2f78','4c59b4','a79ee2',seed=50); moon(c,960,228,108,t,softsing(t)*.8); hill(c,600,60,300,.4,'6a72c2','5a64b4'); hill(c,650,22,420,2,'5c9f98','4f8f8e')
    c.move_to(-20,1100); c.line_to(-20,640); c.line_to(1940,640); c.line_to(1940,1100); c.close_path(); col(c,'5c9f98'); c.fill()
    P=lambda:(c.move_to(930,630),c.curve_to(1010,690,700,700,560,780),c.curve_to(380,880,300,960,260,1100),c.line_to(1700,1100),c.curve_to(1640,960,1480,860,1290,790),c.curve_to(1080,720,1130,680,1010,630),c.close_path())
    P(); g=C.LinearGradient(0,630,0,1080); g.add_color_stop_rgb(0,*hx('cfdcff')); g.add_color_stop_rgb(.4,*hx('8fb4f5')); g.add_color_stop_rgb(1,*hx('6a90e0')); c.set_source(g); c.fill_preserve(); c.set_line_width(12); col(c,'4c8a86'); c.stroke()
    sp=1-.75*ez((t-w(12,3))/3)
    P(); c.save(); c.clip()
    for k in range(9):
        y=700+((k*47+t*14*sp)%360); a=.5*math.sin(pi*cl((y-690)/360)); q=(y-640)/440; xx=960+(k%3-1)*330*q; c.move_to(xx-90*q,y); c.curve_to(xx-40*q,y-14*q,xx+40*q,y+14*q,xx+90*q,y); c.set_line_width(8); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff',a); c.stroke()
    c.restore(); c.new_path()
    c.save(); c.translate(925,812); c.scale(2.0,1.55); SHUT[0]=t>w(12,4); face(c,t,1,44,0,11,0,'ffb0c8'); SHUT[0]=False; mouth(c,26,softsing(t)*.5 if t<w(12,4) else 0,17); c.restore()
    if t>w(12,4): zzz(c,1120,740,t,ez((t-w(12,4))/1.5))
    for q,xs in ((-1,(120,170,215)),(1,(1760,1805,1700))):
        for k,x in enumerate(xs): h=230+(k*43)%70; sw=10*math.sin(t*.7+k); limb(c,x,960,x+sw,960-h,8,'4a8a78'); ell(c,x+sw,950-h,13,42,'9a6a4c')
    for i in range(6): grass(c,(70,330,1560,1850,480,1420)[i],(1000,800,820,900,740,735)[i],'4a8a86',t,i)
    for k in range(5): firefly(c,(230,420,1530,1700,1420)[k],(620,700,640,560,720)[k],t,k)
def scL(c,t):
    # a cloud bed sailing over the sleepy trees
    sky(c,t,'2d3486','5865c4','b3a5e6',seed=60,drift=(t-150)*7); o=softsing(t); mx,my=1500,230
    bm=ez((t-w(13,1)+.8)/1.6)*(1-.6*ez((t-w(14,0)+1)/2)); g=C.LinearGradient(mx,my,800,700); g.add_color_stop_rgba(0,1,.96,.7,.6*bm); g.add_color_stop_rgba(1,1,.96,.7,.08*bm); c.move_to(mx-30,my-60); c.line_to(360,560); c.line_to(1120,900); c.line_to(mx+40,my+70); c.close_path(); c.set_source(g); c.fill()
    moon(c,mx,my,128,t,o*.8 if t<w(13,3) else 0)
    hill(c,900,30,330,(t-150)*.05,'5a64b4')
    for i in range(7):
        x=(i*330-(t-150)*34)%2310-190; sh=t>w(13,4)+.6
        c.save(); c.translate(x,1130+(i%2)*40); c.scale(.72,.72); 
        for dx,dy,r in ((-100,-250,92),(100,-250,92),(0,-310,120),(0,-210,120)): circ(c,dx,dy,r,('4f9d86','5fb296')[i%2])
        c.restore()
    sleepytree(c,1665-(t-155)*1.5,1165,1.1,t,t>w(13,4)+.7); (zzz(c,1715-(t-155)*1.5,560,t,ez((t-w(13,4)-.7)/1.5),2) if t>w(13,4)+.7 else None)
    y=600+14*math.sin(t*.8)
    cloudb(c,760,y+120,2.5,'c3c8f6','aeb4ec')
    you=w(14,0)-.3<t<w(14,2)+.4; me=t>w(14,3)-.2
    q=ez((t-w(14,3))/1.8)
    # duck, bear, bunny sit up, then snuggle under one blanket
    c.save(); c.translate(430,y-6+14*q); c.scale(1.25,1.25); sl=t>w(14,4)+.5
    SHUT[0]=sl; duck(c,t,o,False,1 if you or t<158.5 else 0); nightcap(c,-2,-50,.8,'6fc2a8',1,t); SHUT[0]=False; c.restore()
    pj(c,760,y+222+14*q,1.3,t,o,1 if t<158.5 else 0,0,1 if you else 0,shut=sl)
    c.save(); c.translate(1090,y-10+14*q); c.scale(1.25,1.25); box(c,-52,46,104,130,50,'cdbcf5'); ell(c,0,112,34,42,'eee6ff')
    if you or t<158.5: limb(c,46,88,90+13*math.sin(t*3.2+1),24,27,'cdbcf5')
    else: limb(c,46,88,66,130,27,'cdbcf5')
    limb(c,-46,88,-66,130,27,'cdbcf5'); bunnyhead(c,t,o,sl); c.restore()
    if q>.01:
        top=y+118+200*(1-q); c.save(); P=lambda:(c.move_to(270,top+26),c.curve_to(480,top-16,1040,top-16,1250,top+26),c.line_to(1300,y+262),c.curve_to(1000,y+300,520,y+300,220,y+262),c.close_path()); 
        if top<y+240: quilt(c,P,216,top-10,136,72,8,5,1); c.move_to(270,top+26); c.curve_to(480,top-16,1040,top-16,1250,top+26); c.set_line_width(26); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff'); c.stroke()
        c.restore()
    for dx,s in ((-520,.7),(-250,.8),(60,.85),(380,.8),(600,.62)): cloudb(c,760+dx,y+300,s,'ffffff','e6e9fc')
    for (a,b,word,x) in ((w(14,1)-.15,w(14,2)+.6,'you',760),(w(14,4)-.1,176.8,'me',760)):
        q2=show(a,b,t,.6,.5)
        if q2>.01: heart(c,x+190,y-190-14*math.sin(t*1.5),2.8*q2,'ff9fbc' if word=='you' else 'ffc25a'); txt(c,word,x+190,y-190-14*math.sin(t*1.5),42,'ffffff','e8708a' if word=='you' else 'd9913a',.12,q2)
def scM(c,t):
    # the sun is tucked in behind the quilt hills, the last daylight folds away
    k=ez((t-w(15,0)+.6)/7.6); g=C.LinearGradient(0,0,0,760); [g.add_color_stop_rgb(p,*mix(a,b,k)) for p,a,b in ((0,'6f86dc','2a2f78'),(.55,'f0a9c0','4f5cb8'),(1,'ffd39a','9c93d8'))]; c.set_source(g); c.paint()
    r=random.Random(3)
    for j in range(60): c.arc(1920*r.random(),560*r.random(),1.8+2.4*r.random(),0,2*pi); c.set_source_rgba(1,1,.9,k*(.5+.3*math.sin(t*.9+j))); c.fill()
    y=400+215*ez((t-w(15,0))/5.6); sh=t>w(15,3); glow(c,760,y,420*(1-.5*k),'ffd88a',.6*(1-.4*k)); c.save(); c.translate(760,y); 
    for j in range(12): c.save(); c.rotate(j*pi/6+.1*math.sin(t*.4)); c.move_to(-24,-172); c.line_to(24,-172); c.line_to(0,-222); c.close_path(); col(c,'ffc83f'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(8); c.stroke_preserve(); c.fill(); c.restore()
    circ(c,0,0,154,'ffd65a'); c.scale(1.5,1.5); SHUT[0]=sh; face(c,t,2,36,-14,11,0,'ff9f6b'); SHUT[0]=False; mouth(c,22,0,20); nightcap(c,-4,-76,1.2,'7a8fe8',1,t); c.restore()
    if sh: zzz(c,950,y-120,t,ez((t-w(15,3))/1.5))
    up=ez((t-w(15,4)+.4)/2.4); q0=700-0*up
    P=lambda yy,ph:(lambda:(c.move_to(-60,1200),[c.line_to(x,yy-60*math.sin(x/360+ph)) for x in range(-60,2000,24)],c.line_to(2000,1200),c.close_path()))
    quilt(c,P(760-70*up,-.6),-60,600,170,120,12,5,2); [None for _ in ()]
    c.move_to(-60,760-70*up-60*math.sin(-60/360-.6)); [c.line_to(x,760-70*up-60*math.sin(x/360-.6)) for x in range(-60,2000,24)]; c.set_line_width(30); c.set_line_join(C.LINE_JOIN_ROUND); col(c,'ffffff'); c.stroke()
    c.rectangle(0,0,1920,1080); c.set_source_rgba(.16,.18,.47,.2*k); c.fill()
    if t<187.9 or 1: moon(c,1530,560-330*k,104,t,softsing(t)*.8,gl=k)
    # fold-away toys of the day slide under the blanket edge
def scN(c,t):
    sky(c,t,'2a2f78','4f5cb8','a79ee2',seed=70); moon(c,250,240,112,t,softsing(t)); y=905+8*math.sin(t*.8); cloudb(c,960,y-30,3.0,'c3c8f6','aeb4ec')
    bed(c,960,y+10,1.22,t,[lambda:(c.save(),dh(c,t),c.restore()),lambda:bh(c,t),lambda:bunnyhead(c,t,0,True)],4,770)
    for dx,s in ((-560,.8),(-280,.85),(0,.9),(300,.85),(580,.78)): cloudb(c,960+dx,y+88,s,'ffffff','e6e9fc')
    q=ez((t-188.3)/1.6)
    for k in range(3): zzz(c,(740,1030,1310)[k],(520,500,470)[k],t+k*1.3,q,2)
    for k,(x,s0) in enumerate(((660,189.4),(960,191.4),(1380,193.4))):
        q=ez((t-s0)/1.6); yy=250+12*math.sin(t*.9+k)
        if q>.02:
            glow(c,x,yy,170*q,'ffffff',.35)
            if k==0: c.save(); c.translate(x,yy); c.scale(q,q); toy(c,2,0,0,1.25,.05*math.sin(t)); c.restore()
            elif k==1: 
                for m,h in enumerate(('ff8f9f','ffc27a','ffe27a','9fdca0','8fc7f7','c5aaf2')): c.new_sub_path(); c.arc(x,yy+60,(130-m*13)*q+.1,pi,2*pi); c.set_line_width(14*q); c.set_line_cap(C.LINE_CAP_BUTT); col(c,h); c.stroke()
            else: star(c,x,yy,66*q,'ffe27a',.1*math.sin(t))
def scO(c,t):
    sky(c,t,'2a2f78','4a57b0','a096da',seed=1); sh=t>202
    for k in range(4): cloudb(c,(k*560+140+t*7)%2300-190,(200,350,150,420)[k],.42+.08*(k%2),'b9bdf0','a5a9e6')
    moon(c,400,250,125,t,softsing(t) if t<202 or t>205 else 0,shut=sh)
    valley(c,t,1); sleepytree(c,1620,930,.92,t,True)
    bed(c,560,945,1.0,t,[lambda:dh(c,t),lambda:bh(c,t),lambda:bunnyhead(c,t,0,True)],4,770); zzz(c,700,590,t,1); zzz(c,1770,520,t+1,1,2); zzz(c,560,190,t+2,ez((t-202)/1.5),2)
    for k in range(9): firefly(c,(130,420,900,1080,1250,1480,1580,1820,960)[k],(640,610,700,820,720,640,800,700,880)[k],t,k)
SC=[(scA,0),(scB,31.3),(scC,41.2),(scD,51.2),(scE,62.4),(scF,84.5),(scG,94.6),(scH,112.7),(scI,122.8),(scJ,132.9),(scK,143.1),(scL,155.0),(scM,176.5),(scN,187.1),(scO,197.7)]
X_=1.3
def draw(c,i,t):
    f,a=SC[i]; b=SC[i+1][1] if i+1<len(SC) else DUR; k=cl((t-a)/(b-a+X_)); z=1.0+.035*ez(k) if i%2 else 1.035-.035*ez(k)
    c.save(); c.translate(960,560); c.scale(z,z); c.translate(-960,-560); f(c,t); c.restore()
def frame(t,surf):
    c=C.Context(surf); i=max(k for k,(f,a) in enumerate(SC) if t>=a); a=SC[i][1]
    if i and t<a+X_:
        draw(c,i-1,t); c.push_group(); draw(c,i,t); c.pop_group_to_source(); c.paint_with_alpha(ez((t-a)/X_))
    else: draw(c,i,t)
    def title(a,b2):
        q=show(a,b2,t,1.0,.8)
        if q>.01: txt(c,'Sleepy Little',720,175,170,'ffffff','5b62c8',.2,q,.01*math.sin(t*1.2)); txt(c,'Moon',560,370,230,'ffe27a','5b62c8',.2,q,-.01*math.sin(t*1.2))
    title(.4,13.3)
    q=show(13.9,20.6,t,.9,.8)
    if q>.01: txt(c,'G9 Kids!',700,270,230,'ffe27a','5b62c8',.2,q,.012*math.sin(t*1.4))
    q=show(w(18,0)-.05,208.4,t,.9,.5)
    if q>.01: txt(c,'Goodnight',1130,270,170,'ffffff','5b62c8',.2,q)
    q=back((t-208.6)/1.0) if t>208.6 else 0
    if q>.01: txt(c,'Bye bye!',1130,250,190,'ffe27a','5b62c8',.2,q,.01*math.sin(t*1.4))
    q=back((t-209.3)/1.0) if t>209.3 else 0
    if q>.01: txt(c,'G9 Kids',1130,405,110,'ffffff','e8708a',.22,q)
    lyrics(c,t,L,until=208.4); logo_fade(c,t,DUR,(.12,.13,.36))
if __name__=='__main__': main(frame,sys.argv)
