from cine import *
from lines import load
S0,S1=47.2,79.8
L=load(); LY=Lyrics(L); M=Music(); cx=W/2; u=1.0
GY=H*.80 if VERT else H*.84
DUSK=[(0,'1a1745'),(.28,'3d2d73'),(.5,'8a4a8c'),(.66,'e07f7d'),(.78,'ffc08a'),(1,'ffd9a0')]
NIGHT=[(0,'070b26'),(.4,'14205a'),(.7,'34417f'),(.85,'6a6aa6'),(1,'8f86b8')]
def lay(fn): s,c=new(); r=fn(c); return arr(s)
# 1 porch at dusk
sk1=sky(DUSK); st1=cv2.convertScaleAbs(stars(milky=False,ymax=.4),alpha=.7)
c1=over(cloud(cx+W*.30,H*.60,W*.95,H*.24,4),cloud(cx-W*.42,H*.64,W*.7,H*.16,9))
c1b=cloud(cx-W*.25,H*.30,W*.6,H*.08,12,tones=('4b3f80','7b5596','c77f9c','ffc9b0'))
r1=lay(lambda c:(ridge(c,H*.66,34,'6d4a86',3,h2='5a3d78',trees=60),ridge(c,H*.71,26,'463463',8,h2='38294f',trees=34)))
HS=860 if VERT else 900
def _h(c): grass(c,GY-16,34,900,2,'2c2a4d','191833'); tree(c,cx+HS*.66,GY+4,HS*.74,'241f42','3a2f5c',4,'e79a86'); house(c,cx,GY,HS); person(c,cx+HS*.045,GY+2,HS*.215,coat='4f2f3c',pants='221f3c',hat='4a3527',side=-1)
h1=lay(_h); g1=lay(lambda c:grass(c,GY+HS*.17,86,520,7,'1a1836','0d0c22',('ffcf7a','f58f8f')))
# 2 the turning sky
sk2=sky(NIGHT); st2=stars(700,6,1); c2=over(cloud(cx-W*.35,H*.74,W*.9,H*.17,21,tones=('27306a','43508f','7f86bd','d8d4ee')),cloud(cx+W*.42,H*.72,W*.8,H*.2,24,tones=('27306a','43508f','7f86bd','d8d4ee')))
h2y=H*.83
def _2(c):
    ridge(c,H*.76,26,'1c2350',5,h2='141a40',trees=50); f=lambda x:h2y-90*math.exp(-((x-cx)/(W*.42))**2); c.move_to(-PX,H+PY); [c.line_to(x,f(x)) for x in range(-PX,W+PX+20,14)]; c.line_to(W+PX,H+PY); lin(c,0,h2y-90,0,H,[(0,'151a3c',1),(1,'080a1e',1)]); c.fill(); tree(c,cx+190,f(cx+190)+8,430,'0d1130','1a2150',9); house(c,cx-110,f(cx-110)-4,250,'2a2c56','1b1c40','12132f')
h2=lay(_2)
# 3 the way back
sk3=sky([(0,'0c1138'),(.35,'2a2f78'),(.58,'6b4f96'),(.7,'c9789a'),(.8,'f3a58f'),(1,'f3a58f')]); st3=cv2.convertScaleAbs(stars(320,8,.6,milky=False),alpha=.8)
MX,MY=cx-W*.2,H*(.20 if VERT else .26); c3=over(cloud(cx+W*.36,H*.66,W*.9,H*.22,31),cloud(cx-W*.4,H*.655,W*.75,H*.13,33))
def _3(c):
    ridge(c,H*.685,22,'4c3f7a',14,h2='3a3064',trees=54); hy=H*.73; house(c,cx+40,hy+2,170,'3b3560','292448','1f1b3b'); c.rectangle(-PX,hy,W+2*PX,H); lin(c,0,hy,0,H,[(0,'352c5c',1),(1,'15122e',1)]); c.fill()
    n=40; l,r=[],[]
    for k in range(n+1): q=k/n; y=hy+18+q**1.5*(H+PY-hy); mid=cx+40+math.sin(q*3.1)*70*(1-q)-110*q; w=8+q**1.45*430; l.append((mid-w,y)); r.append((mid+w,y))
    grass(c,hy+14,20,1500,11,'352c5c','211b42',('ffcf7a','f58f8f'))
    poly(c,l+r[::-1],'6d5a86'); poly(c,[(a+(b-a)*.06,y) for (a,y),(b,_) in zip(l,r)]+[(a+(b-a)*.94,y) for (a,y),(b,_) in zip(l,r)][::-1],'57486f')
    for k in range(3,n-1,4): (a,y),(b,_),(a2,y2),(b2,_)=l[k],r[k],l[k+2],r[k+2]; m,m2=(a+b)/2,(a2+b2)/2; w,w2=(b-a)*.012,(b2-a2)*.012; poly(c,[(m-w,y),(m+w,y),(m2+w2,y2),(m2-w2,y2)],'ffd59a',.75)
h3=lay(_3); PH=560 if VERT else 430
def _p(c):
    y=H*.985 if VERT else H*.97; c.save(); c.translate(cx-70,y); c.scale(1,.16); rad(c,0,0,170,'05040f',.8); c.restore(); person(c,cx-70,y,PH,coat='8f4a52',pants='2b2c55',hair='1b1430',long=True,bag='6d4a35',side=1)
p3=lay(_p)
# 4 far away: city window in the rain
sk4=sky([(0,'070a22'),(.45,'1a2458'),(.75,'4a4a92'),(1,'8a62a0')])
b4=lay(lambda c:city(c,H*.80,3,'1b2456','2b3474',('ffd98f','9fc6ff'),hmin=H*.10,hmax=H*.30,lit=.28)); f4=lay(lambda c:city(c,H*.86,8,'0e1436','182050',('ffcf7a','ffe6b0','8fb8ff'),hmin=H*.06,hmax=H*.22,lit=.42))
def _w(c):
    y=H*.80; c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.rectangle(-PX,-PY,LW,LH); mx=W*.07; c.rectangle(mx,H*.06,W-2*mx,y-H*.06); col(c,'0b0a1c'); c.fill()
    for x in ((W*.5,) if VERT else (W*.36,W*.64)): c.rectangle(x-7,H*.06,14,y-H*.06); col(c,'0b0a1c'); c.fill()
    c.rectangle(-PX,y,LW,26); col(c,'2a2348'); c.fill(); person(c,cx+(160 if VERT else 300),H*1.10,H*(.44 if VERT else .72),coat='4a3a66',pants='14122b',hair='1b1430',long=True,rim='9fc0ff',side=-1)
w4=lay(_w)
SH=[(0,53.6),(53.6,60.25),(60.25,67.35),(67.35,72.6),(72.6,999)]
def porch(t,a,z0,z1,b):
    k=ez((t-a)/b); e=M.level(t); cm=Cam(z0+(z1-z0)*k+.006*M.kick(t),dy=8*math.sin(t*.5),dx=10*math.sin(t*.33),fy=GY-HS*.16); fr=np.zeros((H,W,3),np.uint8); cm.put(fr,sk1,.05); cm.put(fr,st1,.05); cm.put(fr,c1b,.12,ox=(t-a)*5); cm.put(fr,c1,.2,ox=-(t-a)*4); cm.put(fr,r1,.45); cm.put(fr,h1,1)
    fl=.86+.05*math.sin(t*7.1)+.04*math.sin(t*17)+.22*e; x,y=cm.pt(cx,GY-HS*.25); glow(fr,x,y,HS*.62,'ff9a3c',.42*fl); glow(fr,x,y,HS*.16,'ffe2a0',.75*fl); cm.put(fr,g1,1.5); motes(fr,t,26,'ffd27a',size=4,a=.9,y0=.55); return fr,e
def shot(i,t):
    if i==0: return porch(t,46.8,1.0,1.17,7.5)
    if i==4: return porch(t,72.3,1.30,1.12,7.5)
    fr=np.zeros((H,W,3),np.uint8); e=M.level(t); kk=M.kick(t)
    if i==1:
        q=t-53.4; cm=Cam(1.12-.10*ez(q/7),dy=-30*(1-ez(q/7)),fy=h2y); cm.put(fr,sk2,.05); a=spin(st2,q*3.2,cx,H*.42); b=np.maximum(a,cv2.convertScaleAbs(spin(st2,q*3.2-1.0,cx,H*.42),alpha=.55)); cm.put(fr,b,.05); cm.put(fr,c2,.25,ox=q*11); cm.put(fr,h2,1)
        x,y=cm.pt(cx-110,h2y-150); glow(fr,x,y,250,'ff9a3c',.6+.35*e); glow(fr,x,y,60,'ffe2a0',.9); motes(fr,t,16,'cfe0ff',size=3,a=.7,y0=.1,y1=.8)
    if i==2:
        q=t-60; cm=Cam(1.0+.13*ez(q/8),fy=H*.70,dx=-14*math.sin(q*.4)); cm.put(fr,sk3,.05); cm.put(fr,st3,.05); x,y=cm.pt(MX,MY,.1); R=int(W*.15 if VERT else H*.15); glow(fr,x,y,R*3.4,'b9a6ff',.5+.2*e); cv2.circle(fr,(int(x*16),int(y*16)),R*16,(190,214,236),-1,cv2.LINE_AA,4)
        for a,b,r in ((-.3,-.2,.22),(.25,.3,.28),(.35,-.35,.12),(-.2,.45,.14)): cv2.circle(fr,(int((x+a*R)*16),int((y+b*R)*16)),int(R*r*16),(172,196,224),-1,cv2.LINE_AA,4)
        cm.put(fr,c3,.22,ox=-q*7); cm.put(fr,h3,1); x,y=cm.pt(cx+40,H*.73-34); glow(fr,x,y,240,'ff9a3c',.7+.4*e); glow(fr,x,y,46,'fff0c0',1); cm.dy=5*math.sin(q*3.4); cm.put(fr,p3,1.35); motes(fr,t,20,'ffd9a0',size=4,a=.8,y0=.6)
    if i==3:
        q=t-67.2; cm=Cam(1.10-.07*ez(q/6),dx=18*ez(q/6)); cm.put(fr,sk4,.05); cm.put(fr,b4,.25); cm.put(fr,f4,.5); glow(fr,cx-W*.1,H*.74,W*.6,'ff9ab0',.28+.2*e); rain(fr,t); cm.put(fr,w4,1.15)
    return fr,e
def frame(t):
    i=next(k for k,(a,b) in enumerate(SH) if t<b); fr,e=shot(i,t); b=SH[i][1]
    if i<4 and t>b-.35: n,_=shot(i+1,t); fr=cv2.addWeighted(fr,1-ez((t-b+.35)/.35),n,ez((t-b+.35)/.35),0)
    fr=grade(fr,e)
    if VERT: text(fr,"For the ones who left home",font('story',70),cx,H*.235,'ffffff',fade(t,46.9,50.2,.1,.4)*(t>47.1)); 
    if t<75.9: LY.draw(fr,t)
    if VERT: cta(fr,t,76.0,'Porch Light Burning')
    logo(fr); f=ez((S1-t)/.5); return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__': main(frame,S0,S1)
