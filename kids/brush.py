from brushkit import *
DUR=101.5
L[0]=[['G',9.0,9.3],['Nine',9.3,9.6],['Kids!',9.6,10.3]]; L[1][0][1]=13.05
W1=lambda i,j:L[i][j][1]
bp=lambda t:beatph(t)/2
hop=lambda t,a=12:a*abs(math.sin(bp(t)*pi))
sway=lambda t,a=.03:a*math.sin(bp(t)*pi)
stroke=lambda t:math.sin(beatph(t)*pi)          # one gentle brush stroke per beat
TRIO=('panda','bunny','bear'); CAPC={'bunny':'8a7ae6','panda':'ff8a5c','bear':'3fa9d8'}
# ---------------------------------------------------------------- bedroom
def beds(c,t,n,sit,shut,o,la='d',ra='d',caps=True):
    c.set_source_rgb(*mix('ffe9c4','6d74b8',n)); c.paint()
    for j in range(24): x=(j%8)*260+((j//8)%2)*130; heart(c,x,120+(j//8)*230,16,mh('ffd9a0','7f86c8',n))
    box(c,-20,800,1960,400,.1,mh('d99a63','5d5290',n)); ell(c,960,985,900,70,mh('9adbd0','5b78b0',n)); 
    def sunmoon():
        if n<.5:
            u=ez((t-12.7)/1.6); hill(c,470,10,120,1,'9fd98a'); sunp(c,960,640-360*u,82,t,o if 13<t<16 else 0); hill2=lambda:None; c.move_to(500,520); c.curve_to(760,400,1160,400,1420,520); c.close_path(); col(c,'86cc78'); c.fill()
        else: moonp(c,960,240,74,t,0)
    window(c,560,90,800,390,n,t,sunmoon)
    for q,x in ((-1,520),(1,1400)): c.move_to(x-q*30,60); c.curve_to(x+q*70,200,x+q*10,330,x+q*54,500); c.line_to(x-q*70,500); c.line_to(x-q*70,60); c.close_path(); col(c,mh('ff9aa8','8a5aa8',n)); c.fill()
    box(c,440,48,1040,26,13,mh('c98a55','7a5a88',n))
    B=(('panda',330,'5cc6bd'),('bunny',960,'ff9fc0'),('bear',1590,'ffb75e'))
    for i,(k,x,h) in enumerate(B):
        s=sit[i]; box(c,x-250,500,500,360,60,mh('c98a55','7a5a88',n)); box(c,x-222,528,444,300,44,mh('e3ab74','8f6c9c',n)); box(c,x-180,640-10,360,150,60,mh('ffffff','d3d6f4',n))
        fr(c,x,960-130*s+(0 if s>.5 else 14)-hop(t+.1*i,5)*s,1.5,t,k,o,la if s>.9 else 'd',ra if s>.9 else 'd',True,0,0,0,(lambda c,k=k,s=s:(nightcap(c,k,CAPC[k],t),grin(c,k,t,.55+.4*min(1,o)) if n>.5 and s>.35 else 0)) if caps else None) if not shut else sleeper(c,x,k,t,s,caps)
        y=770; bl=mh(h,'4a4a90',.35*n); c.save(); rr(c,x-262,y,524,240,50); c.clip(); col(c,bl); c.paint(); [circ(c,x-220+a*88,y+80+(a%2)*70,20,mh('ffffff',h,.35+.2*n)) for a in range(6)]; col(c,mh('ffffff','cfd2f2',n)); c.rectangle(x-262,y,524,40); c.fill(); c.restore()
def sleeper(c,x,k,t,s,caps):
    c.save(); c.translate(x,690+4*math.sin(t*1.6+x)); c.rotate(.07); c.scale(1.5,1.5); SHUT[0]=True; HEAD[k][0](c,t if k!='panda' else 1.72,0); SHUT[0]=False
    if caps: nightcap(c,k,CAPC[k],t)
    c.restore()
def zzz(c,t,x,y,a):
    for j in range(3):
        u=(t*.28+j/3)%1; q=math.sin(pi*u)*a
        if q>.03: txt(c,'z',x+60*u+14*math.sin(t+j),y-120*u,60+30*u,'ffffff','6a7fd0',.22,q)
def s_bed(c,t):
    w=W1(1,3); up=[back((t-w-.12*i)/.6) if t>w+.12*i else 0 for i in range(3)]; asleep=t<w
    beds(c,t,0,up,asleep,sing(t) if t>15.3 else 0,'u' if t<16.6 else 'd','u')
    if asleep: [zzz(c,t,x+90,560,ez((12.6-t)/.6)) for x in (330,960,1590)]
    pop(c,t,w,'Wake up!','ff7a3d',960,560,130,1.4) if 0 else None
# ---------------------------------------------------------------- bathroom, seen from the mirror
def bath(c,t,n=0,tile=('c4efe4','aee3d6')):
    tiles(c,mh(tile[0],'5c74b4',n*.75),mh(tile[1],'5069a8',n*.75)); 
    window(c,1290,110,300,300,n,t,(lambda:moonp(c,1440,235,54,t,0)) if n>.5 else (lambda:(cloud(c,1390+10*math.sin(t*.3),230,.7),cloud(c,1530,330,.5))))
    limb(c,90,330,520,330,16,mh('ffffff','aab4e0',n)); 
    for j,h in enumerate(('ff9fc0','5cc6bd','ffb75e')): box(c,120+j*132,330,112,210,14,mh(h,'4a4a90',.35*n)); box(c,120+j*132,490,112,16,2,mh('ffffff','aab4e0',n))
    box(c,1680,560,190,20,8,mh('ffffff','aab4e0',n)); box(c,1720,470,90,92,16,mh('ff8a6a','7a5a88',n)); [ell(c,1765+q*34,430-abs(q)*-14,18,54,mh('57b86a','3f6f90',n),q*.5) for q in (-1,0,1)]
def held(k,t,at=(0,34),foamy=1,mv=0,cap=None):
    """hat hook: arm + brush in front of the mouth"""
    F=HEAD[k][1] if k!='duck' else 'dfe8f5'; y0=FACE[k][0]
    def f(c):
        if cap: nightcap(c,k,cap,t)
        grin(c,k,t,.8); m=mv*10
        if foamy: foam(c,[(-26,y0+4),(-12,y0+17),(8,y0+20),(24,y0+8),(30,y0+18)],6.5,t)
        brush(c,at[0]+m,at[1],.24,*BC[k],.12,1,0,330); hx_,hy=at[0]+m+66,at[1]+10; limb(c,56,92,hx_+8,hy+8,30,F); circ(c,hx_,hy,17,F)
    return f
def s_grab(c,t):
    bath(c,t); a,b=W1(2,0),W1(2,4); o=sing(t); gb=ez((t-a-.1)/.6); gp=ez((t-b-.05)/.6)
    def arm_(k,g): return (92+10*math.sin(t*4)*g,14) if g>.95 else (40+52*g,120-106*g)
    for k,x,g in (('bunny',620,gb),('panda',1300,gp)):
        q=1 if k=='bunny' else -1; p=(q*(40+66*g),120-110*g+4*math.sin(t*5)*g)
        fr(c,x,1010-hop(t,10),2.35,t,k,o,p if q<0 else 'd',p if q>0 else 'd',False,sway(t))
    counter(c); cx,cy=960,862; 
    # brushes: in the cup, then in the hands
    for k,x,g,q in (('bunny',620,gb,1),('panda',1300,gp,-1)):
        hx_=x+2.35*q*(40+66*g); hy=1010-hop(t,10)-180*2.35+2.35*(120-110*g+4*math.sin(t*5)*g)
        sx,sy=cx+q*-24,cy-150; ex,ey=hx_,hy-70; X,Y=sx+(ex-sx)*g,sy+(ey-sy)*g-110*math.sin(pi*g); brush(c,X,Y-60*0-70,.62,*BC[k],pi/2,1 if q<0 else -1,0,330)
        if g>.6: circ(c,hx_,hy,18*2.35*ez((g-.6)/.3)+.1,HEAD[k][1])
    cup(c,cx,cy,1.25)
    pop(c,t,b+.3,'Mine too!','2fa39c',960,250,130,1.4)
# ---------------------------------------------------------------- tiny dot
def s_dot(c,t):
    tiles(c,'ffe3ef','ffd2e4',170,t*8); bubbles(c,t,12,.8,2)
    d=W1(3,3); k=ez((t-W1(3,2)-.1)/.7); y=640+8*math.sin(t*2); brush(c,560,y,2.6,*BC['bunny'],0,1,.8*back(k) if k<1 else .8,440)
    # the tube
    q=1-ez((t-24.6)/.8); sq=.12*math.sin(pi*cl((t-W1(3,2)+.1)/.9)); c.save(); c.translate(560,y-330-40*(1-ez((t-21.7)/.8))*4-260*(1-q)); c.rotate(.0)
    box(c,-34,-6+70,68,60,12,'ffffff'); c.scale(1-sq,1); c.move_to(-60,74); c.line_to(60,74); c.line_to(120,-190); c.line_to(-120,-190); c.close_path(); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(24); col(c,'5cc6bd'); c.stroke_preserve(); c.fill(); box(c,-136,-222,272,44,12,'ffffff'); c.save(); c.translate(0,-80); c.scale(1.35,1.35); face(c,t,2,28,-12,9.5,sing(t)); mouth(c,14,sing(t),14); c.restore(); c.restore()
    if 0<k<1: ell(c,560,y-210+60*k,16,24,'7fe0c8')
    for i,(kk,x) in enumerate((('bunny',1270),('panda',1610))): fr(c,x,y-44-hop(t+.1*i,12),1.12,t,kk,sing(t),'d','d',False,sway(t),-.8)
    q=show(W1(3,2),26,t,.4)
    if q>.01: txt(c,'tiny dot!',1000,815,140,'ffffff','2fa39c',.22,q,.02*math.sin(t*3)); 
    if t>d+.1: q=ez((t-d-.1)/.4); c.new_sub_path(); c.arc(560,y-172,(70+6*math.sin(t*5))*q+.1,0,2*pi); c.set_line_width(9); c.set_dash([24,18],t*20); col(c,'ff7a3d'); c.stroke(); c.set_dash([])
# ---------------------------------------------------------------- ready, steady, off we go
def s_ready(c,t):
    bath(c,t); r,s,g=W1(4,0),W1(4,1),W1(4,2); o=sing(t); go=ez((t-g)/.25)
    for i,(k,x) in enumerate(zip(TRIO,(420,960,1500))):
        lean=0 if t<s else (1-go); h=hop(t,8)+120*math.sin(pi*cl((t-g-.1*i)/.55)); p=(62,70) if t<s else ((40,50) if t<g else (104,2))
        def br(c,k=k,p=p): brush(c,p[0],p[1]-34,.26,*BC[k],pi/2,-1,1,300); circ(c,*p,18,HEAD[k][1])
        fr(c,x,1030-h,2.1,t,k,o,'d' if t<g else 'u',p,False,sway(t),0,.8*lean,br)
    counter(c)
    for w,e,s_,h,x in ((r,s,'Ready...','e8413c',430),(s,g,'Steady...','ff9a1f',960),(g,30.3,'Off we go!','2f9e4f',1000)):
        q=show(w-.03,e-.02,t,.3,.2)
        if q>.01: txt(c,s_,900,215,170,'ffffff',h,.22,q,.02*math.sin(t*4))
# ---------------------------------------------------------------- choruses, close up
def arrow(c,x,y,s,up,h):
    c.save(); c.translate(x,y); c.scale(s,s*(1 if up else -1)); c.move_to(0,-90); c.line_to(80,0); c.line_to(34,0); c.line_to(34,86); c.line_to(-34,86); c.line_to(-34,0); c.line_to(-80,0); c.close_path(); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(26); col(c,'ffffff'); c.stroke_preserve(); col(c,h); c.fill(); c.restore()
def brushing(k,t,where):
    y0,w,d=FACE[k]
    def f(c):
        m=stroke(t)
        if where=='top': y,fl=y0+7,1
        elif where=='bot': y,fl=y0+d*.8,-1
        elif where=='front':
            a=t*5; y,fl=y0+9+4.5*math.sin(a),1; m=.42*math.cos(a)
        elif where=='back': y,fl=y0+10,1; m=.95+.12*stroke(t)
        elif where=='side': y,fl=y0+9,1; u=ez((t-W1(11,2)+.3)/.3); m=m*(1-u)+u*(-.95+1.9*ez((t-W1(11,4)+.25)/.5))
        else: return
        x=m*w*.62; pts=[(-w*.8+j*w*.27,y+ (5 if j%2 else 11)*(1 if where!='bot' else -.2)+3) for j in range(7)] if where!='back' else [(w*.5,y+12),(w*.8,y+6),(w*.95,y+14),(w*.65,y+18)]
        foam(c,pts[::1],4.2,t); brush(c,x,y+2,.27,*BC[k],.10 if fl>0 else -.10,fl,0,400)
    return f
def glowstars(c,t,x,y,a,rad=330):
    if t<a: return
    for j in range(9):
        an=j*2*pi/9+.3; q=ez((t-a-.05*j)/.4)*(.65+.35*math.sin(t*4+j*1.7)); sparkle(c,x+rad*1.25*math.cos(an),y+rad*math.sin(an),46*q,('fff2a8','ffffff')[j%2])
def where(t,i):
    top,bot,lk=W1(i,0),W1(i+2,0),W1(i+3,0)
    return None if t>=lk-.05 else 'bot' if t>=bot-.1 else 'top'
def rays(c,x,y,t,a,b):
    c.set_source_rgb(*hx(a)); c.paint(); col(c,b)
    for j in range(12): an=j*pi/6+t*.06; c.move_to(x,y); c.line_to(x+1700*math.cos(an),y+1700*math.sin(an)); c.line_to(x+1700*math.cos(an+pi/12),y+1700*math.sin(an+pi/12)); c.close_path()
    c.fill()
def s_ch1(c,t):
    rays(c,960,560,t,'a9e4f7','bdecfa'); bubbles(c,t,12,.8,5); w=where(t,5); g=W1(8,6); X,Y=960,560-hop(t,8)
    big(c,'bunny',X,Y,4.15,t,1,{'top':'top','bot':'bot'}.get(w),brushing('bunny',t,w),arms=None,rot=sway(t,.02) if not w else 0)
    if w:
        q=1
        arrow(c,1530,600+(-14 if w=='top' else 14)*abs(stroke(t)),1.25,w=='top','ff7fae' if w=='top' else '2fb5ae'); txt(c,'Top' if w=='top' else 'Down below',1530,400,150 if w=='top' else 104,'ffffff','ff5f98' if w=='top' else '24958f',.22)
        tooth(c,360,880,1.6,t,1,sing(t),bp(t)*pi,BC['panda'],hop(t,14))
    else:
        tooth(c,330,880,1.6,t,1,sing(t),bp(t)*pi,None,hop(t,30)); tooth(c,1590,880,1.6,t,0,sing(t),bp(t)*pi+1,None,hop(t+.2,30))
        glowstars(c,t,960,X*0+690,g,330)
# ---------------------------------------------------------------- tooth friends dance
def s_parade(c,t):
    rays(c,960,900,t,'c9bdf5','d5cbfa'); bubbles(c,t,14,.8,8)
    box(c,-20,800,1960,400,.1,'ff9fc0'); box(c,-20,800,1960,26,.1,'ffc9dd'); [circ(c,60+j*180,890+(j%2)*70,16,'ffb6d0') for j in range(11)]
    for j in range(5):
        x=960+(j-2)*345; k=j%3; tooth(c,x+40*math.sin(bp(t)*pi),870+(j%2)*30,1.45,t,j,.8*abs(math.sin(beatph(t)*pi/2)),bp(t)*pi+j,BC[TRIO[k]] if j%2==0 else None,hop(t+.13*j,46))
        if j%2: sparkle(c,x+120,430+30*math.sin(t*3+j),40+10*math.sin(t*5+j),'fff2a8')
# ---------------------------------------------------------------- verse 2 close-ups
def s_round(c,t):
    rays(c,960,560,t,'ffe3a6','ffecc0'); bubbles(c,t,10,.8,3); a=W1(9,0)
    big(c,'panda',960,540-hop(t,6),4.0,t,1,'front' if t>W1(9,4) else None,brushing('panda',t,'front'))
    # round and round arrows
    for x,q in ((330,1),(1590,1)):
        z=ez((t-a+.2)/.5); c.save(); c.translate(x,540); c.scale(z+.01,z+.01); c.rotate(t*2.2*q)
        for j in (0,1): c.new_sub_path(); c.arc(0,0,120,j*pi+.3,j*pi+pi-.45); c.set_line_width(40); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff'); c.stroke_preserve(); c.set_line_width(26); col(c,'ff8a3c'); c.stroke(); an=j*pi+pi-.35; tri(c,[(120*math.cos(an)+46*math.cos(an),120*math.sin(an)+46*math.sin(an)),(74*math.cos(an),74*math.sin(an)),(120*math.cos(an+.42),120*math.sin(an+.42))],'ff8a3c',10)
        c.restore()
def s_back(c,t):
    rays(c,960,560,t,'bfeec2','cdf4d0'); bubbles(c,t,10,.8,4); b=W1(10,2)
    big(c,'bear',900,555-hop(t,6),4.15,t,1.12,'back',brushing('bear',t,'back'))
    for q in (-1,):
        z=show(b-.03,52.2,t,.4)
        if z>.01: txt(c,'the back ones',345,112,92,'ffffff','2f9e4f',.22,z); 
    if t>W1(10,6)-.1: tooth(c,330,890,1.55,t,2,sing(t),bp(t)*pi,None,hop(t,26)); q=ez((t-W1(10,6))/.4); [sparkle(c,330+a,560+b2,40*q,'fff2a8') for a,b2 in ((-150,-40),(150,-90),(0,-60-60))]
def s_side(c,t):
    rays(c,960,560,t,'ffc9dd','ffd8e6'); bubbles(c,t,10,.8,6); s1=W1(11,2)
    tk=t<s1; big(c,'bunny',960,570-hop(t,8),4.05,t,1,None,brushing('bunny',t,'side'),shut=tk and t>W1(11,0),rot=.05*math.sin(t*8) if tk else 0)
    for i,w in enumerate((W1(11,0),W1(11,1))): pop(c,t,w,'Tickle!','ff5f98',(330,1590)[i],(360,360)[i],130,1.1)
    for w0,w1,x,q in ((W1(11,2),W1(11,4),330,-1),(W1(11,4),56.3,1590,1)):
        z=show(w0-.03,w1,t,.3)
        if z>.01: c.save(); c.translate(x+q*14*math.sin(t*6),560); c.rotate(q*pi/2); arrow(c,0,0,1.5*z,True,'2fb5ae'); c.restore(); txt(c,'side',x,350,130,'ffffff','24958f',.22,z)
def s_smile(c,t):
    bath(c,t); a,b=W1(12,0),W1(12,4); k=.35+.3*ez((t-a)/.6)+.45*ez((t-b)/.9); o=sing(t)
    for i,(kk,x) in enumerate(zip(TRIO,(420,960,1500))): big(c,kk,x,500-hop(t+.1*i,12)+(40 if kk=='bunny' else 0),2.75,t,k,rot=sway(t,.04))
    counter(c,870); w=W1(12,6)
    if t>w: [sparkle(c,x+dx,560+dy,44*ez((t-w-.1*j)/.3)*(.7+.3*math.sin(t*5+j)),'fff2a8') for j,(x,dx,dy) in enumerate(((420,150,-10),(960,-150,40),(1500,150,-10),(960,160,-20)))]
    z=show(b,60.9,t,.4)
    if z>.01: txt(c,'big and wide!',900,120,120,'ffffff','ff7a3d',.22,z)
# ---------------------------------------------------------------- chorus 2: brush along with the friends
def chart(c,x,y,t,w):
    """big model smile: the row being brushed lights up"""
    c.save(); c.translate(x,y); box(c,-330,-150,660,300,60,'ffffff'); box(c,-306,-128,612,256,46,'ff8fa8'); box(c,-280,-104,560,208,50,'a8385a')
    for r,nm in ((0,'top'),(1,'bot')):
        for j in range(7):
            lit=w==nm; yy=-104 if r==0 else 22; box(c,-268+j*77,yy+(0 if r==0 else 0),72,82,20,mh('ffffff','8fe0ff',.4+.5*(.5+.5*math.sin(t*4))) if lit else 'ffffff')
    if w: brush(c,170*stroke(t),(-50 if w=='top' else 50),1.0,*BC['bear'],0,1 if w=='top' else -1,0,430)
    else: [sparkle(c,-220+j*110,-40+80*(j%2),34+12*math.sin(t*5+j),'fff2a8') for j in range(5)]
    c.restore()
def s_ch2(c,t):
    tiles(c,'ffe7b8','ffdca0'); bubbles(c,t,12,.9,9); w=where(t,13); g=W1(16,6); o=sing(t)
    chart(c,960,205+6*math.sin(t*2),t,w)
    for i,(k,x) in enumerate(zip(TRIO,(400,960,1520))):
        hk=held(k,t,(0,FACE[k][0]+(8 if w=='top' else 21)),1,stroke(t+.0*i)*.9) if w else (lambda c,k=k:grin(c,k,t,1))
        fr(c,x,1120-hop(t+.08*i,10)-(0 if w else hop(t,16)),2.2,t,k,0,'d' if w else 'u','d' if w else 'u',False,sway(t),0,0,hk)
        if not w and t>g: [sparkle(c,x+dx,660+dy,40*ez((t-g-.08*j)/.3)*(.7+.3*math.sin(t*5+j+i)),'ffffff') for j,(dx,dy) in enumerate(((-150,-60),(150,-90),(120,70)))]
    counter(c,900,'ffffff','5cc6bd')
    if w:
        for x in (330,1590): arrow(c,x,(205+(-12 if w=='top' else 12)*abs(stroke(t))),1.0,w=='top','ff7fae' if w=='top' else '2fb5ae')
# ---------------------------------------------------------------- moon over the cottage
def s_moon(c,t):
    sky(c,'1b2560','5a62b8'); [circ(c,(k*197)%1920,(k*83)%560,3+1.6*math.sin(t*1.5+k),'fff6c9') for k in range(46)]
    u=ez((t-70.8)/2.6); moonp(c,960+330,620-360*u,120,t,sing(t)); hill(c,690,30,300,1,'34508c'); hill(c,770,16,340,2,'2c4680')
    for x,s in ((130,1.7),(1800,1.8),(1500,1.2)): tree(c,x,800,s,'2f6a78',0)
    # toadstool cottage
    x=600; box(c,x-170,480,340,370,60,'f7e6cf'); c.move_to(x-330,520); c.curve_to(x-330,230,x+330,230,x+330,520); c.curve_to(x+200,570,x-200,570,x-330,520); c.close_path(); col(c,'e0607a'); c.fill(); [ell(c,x+a,b,r,r*.7,'ffd9e0') for a,b,r in ((-200,440,40),(-60,360,46),(110,420,54),(230,480,30),(-90,490,30))]
    box(c,x+20,680,110,170,50,'8a5a78'); circ(c,x+108,770,8,'ffd84a'); 
    c.save(); circ(c,x-70,660,74,'ffffff'); c.new_sub_path(); c.arc(x-70,660,60,0,2*pi); c.clip(); col(c,'ffe29a'); c.paint(); c.translate(x-70,690-hop(t,4)); c.scale(.62,.62); HEAD['bunny'][0](c,t,sing(t)); nightcap(c,'bunny',CAPC['bunny'],t); c.restore()
    hill(c,850,8,260,0,'24396e'); [ (circ(c,(200+k*230+40*math.sin(t*.7+k))%1900,720+60*math.sin(t*.9+k*2),6+2*math.sin(t*3+k),'fff2a8')) for k in range(8)]
def s_night(c,t):
    bath(c,t,1); o=sing(t); w=W1(18,5) if len(L[18])>5 else 99
    for i,(k,x) in enumerate(zip(TRIO,(420,960,1500))):
        fr(c,x,1050-hop(t+.1*i,8),2.1,t,k,0,'d','d',False,sway(t),0,0,held(k,t,(0,FACE[k][0]+12),1,stroke(t)*.9,CAPC[k]))
    counter(c,870,'dfe3fa','8a78c8'); z=show(W1(18,0),W1(18,3),t,.35)
    if z>.01: txt(c,'One more brush!',800,190,130,'ffffff','6a5ad6',.22,z,.02*math.sin(t*3))
# ---------------------------------------------------------------- spit it out, rinse the sink
def s_sink(c,t):
    bath(c,t,1); sp=W1(19,2); ri=W1(19,4); ok=W1(19,6); bend=ez((t-79.9)/.5)*(1-ez((t-81.8)/.6))
    for i,(k,x) in enumerate((('bunny',620),('bear',1300))):
        q=1 if x<960 else -1
        big(c,k,x+q*70*bend,390+110*bend-hop(t,8)*(1-bend),2.15,t,0 if bend>.4 else .8,look=q*.6*bend,rot=q*.16*bend,cap=CAPC[k],shut=0,arms=None)
        if bend>.4: c.save(); c.translate(x+q*70*bend,390+110*bend); c.scale(2.15,2.15); c.rotate(q*(.16*bend+.05)); ell(c,0,FACE[k][0]+14,9,8,'7a2745'); c.restore()
    # sink
    c.rectangle(-40,820,2000,400); col(c,'8a78c8'); c.fill(); box(c,-40,800,2000,46,20,'dfe3fa')
    ell(c,960,830,560,96,'ffffff'); ell(c,960,832,510,76,'c9d6f2'); c.save(); c.scale(1,1); ell(c,960,846,400,50,'b4c4ea'); circ(c,960,856,1,'8fa2d0'); ell(c,960,858,40,12,'7f90c4'); c.restore()
    f=ez((t-sp-.25)/.4)*(1-ez((t-ri-.5)/1.3))
    if sp-.05<t<sp+.55:
        u=cl((t-sp)/.5); [circ(c,x0+(960+q*130-x0)*u,600+(840-600)*u*u-20*math.sin(pi*u),16,'ffffff') for q,x0 in ((-1,715),(1,1205))]
    if f>.01: foam(c,[(960+q*130+dx*f,836+dy) for q in (-1,1) for dx,dy in ((-60,6),(-26,-8),(8,8),(44,-4),(70,8))],26*f,t)
    # tap
    w=ez((t-ri+.1)/.25)*(1-ez((t-83.9)/.3))
    limb(c,960,770,960,600,40,'9fb0d8'); c.move_to(960,610); c.curve_to(960,560,1000,556,1010,600) ; c.set_line_width(36); col(c,'9fb0d8'); c.stroke(); limb(c,1010,596,1010,640,34,'8597c6'); box(c,905,752,110,34,14,'8597c6'); circ(c,960,556,24,'5cc6bd')
    if w>.02: limb(c,1010,664,1000,848,24*w,'7fd0f5'); limb(c,1006,664,996,846,7*w,'e2f7ff'); [ (c.save(),c.translate(1000,848),c.scale(1,.18),c.new_sub_path(),c.arc(0,0,60+300*((t*.9+j/3)%1),0,2*pi),c.restore(),c.set_line_width(6),col(c,'ffffff',w*(1-(t*.9+j/3)%1)),c.stroke()) for j in range(3)]
    if t>ok: [sparkle(c,960+dx,820+dy,50*ez((t-ok-.1*j)/.3)*(.7+.3*math.sin(t*5+j)),'ffffff') for j,(dx,dy) in enumerate(((-400,20),(-200,46),(250,40),(430,10)))]
# ---------------------------------------------------------------- one big wink
def s_mirror(c,t):
    tiles(c,'5f6fb6','5464aa'); w=W1(20,5); q=ez((t-w+.05)/.12)*(1 if t<89.3 else 1-ez((t-89.3)/.15))
    box(c,110,40,1540,850,150,'ffc46b'); box(c,144,74,1472,782,122,'ffe0a3'); c.save(); rr(c,166,96,1428,738,106); c.clip(); g=C.LinearGradient(0,90,0,830); g.add_color_stop_rgb(0,*hx('8fa6e6')); g.add_color_stop_rgb(1,*hx('c3cdf6')); c.set_source(g); c.paint()
    for i,(k,x) in enumerate(zip(TRIO,(410,850,1280))): big(c,k,x,545-hop(t+.1*i,8)+(25 if k=='bunny' else 0),2.45,t,.9,wk=q if q>.4 else 0,cap=CAPC[k],rot=.08*q)
    c.save(); col(c,'ffffff',.16); [ (c.move_to(a,834),c.line_to(a+340,96),c.line_to(a+340+w_,96),c.line_to(a+w_,834),c.close_path(),c.fill()) for a,w_ in ((300,90),(430,30),(1050,120))]; c.restore(); c.restore()
    if q>.4: [sparkle(c,x+150,430,58*ez((t-w-.08*j)/.3),'fff2a8') for j,x in enumerate((410,850,1280))]
    pop(c,t,w,'Wink!','ff7a3d',880,140,150,1.6)
# ---------------------------------------------------------------- goodnight
def s_good(c,t):
    gn=W1(21,2); dn=ez((t-gn-.9)/1.6); sl=t>94.7
    if not sl: beds(c,t,1,[1-dn]*3,False,sing(t),'d','w' if t>gn-.1 else 'd')
    else: beds(c,t,1,[0]*3,True,0)
    if gn-1.6<t<94: [sparkle(c,x+60,560-20,40*ez((t-W1(21,0)-.1*j)/.3)*ez((gn+.4-t)/.4),'ffffff') for j,x in enumerate((330,960,1590))]
    c.set_source_rgba(.07,.09,.3,.22*ez((t-94)/3)); c.paint()
    if sl: [zzz(c,t,x+100,560,ez((t-95.4)/1)) for x in (330,960,1590)]
    q=back((t-95.3)/.7) if t>95.3 else 0
    if q>.01: txt(c,'Bye bye!',960,205,200,'ffd84a','3a4aa8',.2,q,.02*math.sin(t*3))
    q=back((t-96)/.7) if t>96 else 0
    if q>.01: txt(c,'G9 Kids',960,375,115,'ffffff','ff7a3d',.22,q)
SC=[(0,s_bed),(17.3,s_grab),(21.7,s_dot),(26.0,s_ready),(30.45,s_ch1),(40.6,s_parade),(43.4,s_round),(47.75,s_back),(52.15,s_side),(56.3,s_smile),(60.85,s_ch2),(70.95,s_moon),(75.4,s_night),(79.65,s_sink),(84.7,s_mirror),(89.95,s_good)]
def frame(t,surf):
    c=C.Context(surf); i=max(k for k,(a,_) in enumerate(SC) if a<=t)
    if i+1<len(SC) and t>SC[i+1][0]-.35: SC[i][1](c,t); bubwipe(c,t,SC[i+1][0],lambda:SC[i+1][1](c,t),.7)
    elif i and t<SC[i][0]+.35: SC[i-1][1](c,t); bubwipe(c,t,SC[i][0],lambda:SC[i][1](c,t),.7)
    else: SC[i][1](c,t)
    for a,b in ((.15,8.7),(10.6,12.75)):
        q=show(a,b,t,.6)
        if q>.01: txt(c,'Brush Brush Brush',960,200,170,'ffd84a','2f6fd0',.2,q,.012*math.sin(t*3)); txt(c,'Your Teeth!',960,390,190,'ffffff','ff5f98',.2,q,-.012*math.sin(t*3))
    q=show(8.98,10.5,t,.4)
    if q>.01: txt(c,'G9 Kids!',960,290,235,'ffd84a','ff5f4a',.2,q,.03*math.sin(t*6))
    lyrics(c,t,L,until=95.0); logo_fade(c,t,DUR,(.1,.12,.35) if t>50 else (1,1,1))
if __name__=='__main__': main(frame,sys.argv)
