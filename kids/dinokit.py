# Dinosaur-play kit: friendly dinosaurs (front view, separate feet, arms, tail) and Bear/Duck in dinosaur costume.
from kit import *
import kidlib as K
NOP=lambda *a,**k:None
def taper(c,p0,p1,p2,r0,r1,h,n=30):
    for i in range(n+1):
        u=i/n; x=(1-u)**2*p0[0]+2*u*(1-u)*p1[0]+u*u*p2[0]; y=(1-u)**2*p0[1]+2*u*(1-u)*p1[1]+u*u*p2[1]; circ(c,x,y,r0+(r1-r0)*u,h)
def tri(c,pts,h,w=10):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); col(c,h); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(w); c.stroke_preserve(); c.fill()
def eyes(c,t,seed,ex,ey,r,o,ck,look=0,shut=False):
    c.save(); c.translate(look*14,0); SHUT[0]=shut; face(c,t,seed,ex,ey,r,o,ck); SHUT[0]=False; c.restore()
#        main     dark     belly    accent
PAL={'rex':('ff9166','ee7448','ffe7bd','ffc93c'),'trike':('ffcf4d','eeb02c','fff3cf','ff8f5a'),'steg':('63c98a','45ab6d','e3f7cf','ff9f45'),'long':('62bdec','3f9fd4','ddf3ff','2f86c4'),
     'pink':('ff9fc0','f07fa6','ffe6ee','ffcf4d'),'lime':('a6d957','86bd3a','f2fbd5','ff9f45'),'aqua':('5fd0c5','3fb2a8','defaf5','ff8fb3')}
def head(c,t,k,o,look=0,shut=False,back=False):
    F,D,B,A=PAL[k]; mo=min(o,2.6)
    if k=='rex':
        for x,y in ((-52,-84),(0,-96),(52,-84)): tri(c,[(x-20,y+16),(x+20,y+16),(x,y-24)],A)
        rr(c,-116,-88,232,176,78); col(c,F); c.fill()
        if back: return
        ell(c,look*16,34,98,56,'ffb48f'); [ell(c,s*22+look*18,8,6,8,'d9623a') for s in (-1,1)]; eyes(c,t,1,54,-30,13,o,'ff6f61',look,shut)
        c.save(); c.translate(look*18,0); mouth(c,40,mo,44); 
        if mo>.3: [tri(c,[(s*24-7,42),(s*24+7,42),(s*24,54)],'ffffff',4) for s in (-1,1)]
        c.restore()
    elif k=='trike':
        for j in range(9): a=pi+.02+j*(pi-.04)/8*1.0; a=pi*.86+j*pi*1.28/8; circ(c,142*math.cos(a),142*math.sin(a)-6,26,'ffffff' if 0 else D)
        circ(c,0,-6,140,A); circ(c,0,-6,112,'ffab78'); [circ(c,92*math.cos(a),92*math.sin(a)-20,13,A) for a in (pi*1.08,pi*1.3,pi*1.7,pi*1.92)]
        ell(c,0,4,94,88,F)
        if back: circ(c,0,-6,140,A); return
        for s in (-1,1): c.move_to(s*34,-62); c.curve_to(s*40,-100,s*50,-130,s*76,-152); c.curve_to(s*82,-120,s*78,-84,s*66,-48); c.close_path(); col(c,'fffaf0'); c.fill()
        eyes(c,t,3,46,-14,12,o,'ff8f6a',look,shut); c.save(); c.translate(look*16,0); ell(c,0,40,56,38,'ffe08a'); tri(c,[(-13,22),(13,22),(0,-12)],'fffaf0',8); mouth(c,46,mo,30); c.restore()
    elif k in ('steg','long'):
        if k=='long': [ell(c,s*76,-34,26,14,F,s*-.5) for s in (-1,1)]
        ell(c,0,0,96,80,F)
        if k=='steg': tri(c,[(-16,-74),(16,-74),(0,-108)],A,12)
        if back: return
        ell(c,look*14,30,72,44,B); [ell(c,s*16+look*18,10,5,7,D) for s in (-1,1)]; eyes(c,t,5 if k=='steg' else 2,48,-18,12.5,o,'ff9aa2',look,shut); c.save(); c.translate(look*18,0); mouth(c,36,mo,30); c.restore()
def plates(c,k):
    if k!='steg': return
    for a,q in ((-150,.8),(-122,1),(-90,1.12),(-58,1),(-30,.8)):
        c.save(); c.translate(0,-250); c.rotate(math.radians(a+90)); c.translate(0,-120); c.scale(q,q); tri(c,[(-34,30),(-44,-24),(0,-100),(44,-24),(34,30)],'ff9f45',18); tri(c,[(-16,14),(-20,-20),(0,-62),(20,-20),(16,14)],'ffc27a',8); c.restore()
def dino(c,x,y,s,t,k,o=0,l=(0,0),arm='down',av=0,ts=None,bow=0,neck=0,look=0,shut=False,sx=1,rot=0,sq=0):
    F,D,B,A=PAL[k]; back=sx<0; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*max(.34,abs(sx))*(1+.05*sq),s*(1-.06*sq)); ts=.85+.1*math.sin(t*2) if ts is None else ts
    if not back: taper(c,(0,-95),(ts*190,-20),(ts*262,-150),62,12,D); 
    if not back: plates(c,k)
    for i,q in enumerate((-1,1)):
        u=l[i]; c.save(); c.translate(q*(62+u*.10),-u); box(c,-40,-120,80,112,34,D); c.restore()
    c.save(); c.translate(0,bow*26); c.scale(1,1-.1*bow); ell(c,0,-190,124,136,F)
    if k=='long': taper(c,(0,-250),(0,-290),(0,-330),70,60,F)
    if not back:
        ell(c,0,-172,84,102,B); c.set_line_width(5); col(c,mh(B,F,.35)); [(c.move_to(-60+abs(q)*3,-172+q*30),c.curve_to(-30,-160+q*30,30,-160+q*30,60-abs(q)*3,-172+q*30)) for q in (-1.4,0,1.4)]; c.stroke()
        for px,py in ((-104,-230),(-108,-170),(104,-238),(108,-180)): ell(c,px*.98,py,9,13,D)
    c.restore()
    for i,q in enumerate((-1,1)): c.save(); c.translate(q*(62+l[i]*.10),-l[i]); ell(c,q*6,-20,54,27,F); [circ(c,q*6+d,-10,10,B) for d in (-28,0,28)]; c.restore()
    if back: plates(c,k); taper(c,(0,-110),(ts*150,-20),(ts*240,-120),66,12,D)
    if k=='long':
        hx0,hy=look*min(neck*.35,185),-330-neck; 
        taper(c,(0,-330),(0,-300-neck*.6),(hx0,hy+20+bow*92),60,46,F,int(24+neck/12)); 
        for j in range(int(neck//110)): u=(j+.6)/max(1,neck/110); circ(c,(u*u)*hx0+(-18 if j%2 else 18),-290-neck*u,13,D)
    else: hx0,hy=0,-356
    # arms
    ln=58 if k=='rex' else 84
    for q in (-1,1):
        X0,Y0=q*104,-244+bow*36; 
        if arm=='down': a=1.05
        elif arm=='up': a=1.05-(1.05+1.25)*av+.06*math.sin(t*7+q)
        elif arm=='wiggle': a=.1+.55*math.sin(t*15+q)
        elif arm=='wave': a=-1.0+.3*math.sin(t*8) if q>0 else 1.05
        elif arm=='flap': a=.2-1.0*av
        elif arm=='floor': a=1.05+.35*av; ln=(58 if k=='rex' else 84)+130*av
        else: a=1.05
        ex,ey=X0+q*ln*math.cos(a),Y0+ln*math.sin(a); limb(c,X0,Y0,ex,ey,34,D); circ(c,ex,ey,20,F)
    c.save(); c.translate(hx0,hy+bow*92+(6*math.sin(t*2.2+len(k)))*(1-bow)); c.rotate(look*.12); head(c,t,k,o,look,shut,back); c.restore(); c.restore()
def baby(c,x,y,s,t,k,o=0,l=(0,0),arm=0,shut=False,rot=0,shell=True,look=0):
    F,D,B,A=PAL[k]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); taper(c,(0,-34),(60,-6),(92,-50),24,6,D)
    for i,q in enumerate((-1,1)): ell(c,q*26,-12-l[i]*.5,24,14,D)
    ell(c,0,-54,48,50,F); ell(c,0,-48,30,36,B); [limb(c,q*40,-70,q*(68),-58-46*arm-8*math.sin(t*9+q)*arm,17,D) for q in (-1,1)]
    c.translate(0,-142); c.rotate(look*.1); [tri(c,[(x0-11,-58),(x0+11,-58),(x0,-86)],A,8) for x0 in ((-34,0,34) if not shell else ())]; ell(c,0,0,82,72,F); ell(c,0,28,50,32,B); SHUT[0]=shut
    if shut:
        for q in (-1,1): c.new_sub_path(); c.arc(q*36,-12,14,.15*pi,.85*pi); c.set_line_width(6); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'2b2140'); c.stroke(); ell(c,q*54,14,13,8,'ff8fa8')
    else: face(c,t,len(k)+ord(k[0]),36,-8,11.5,o,'ff8fa8')
    SHUT[0]=False; mouth(c,30,o,18)
    if shell:
        c.move_to(-70,-34); [c.line_to(-70+j*20,-34+(16 if j%2 else -4)) for j in range(1,8)]; c.curve_to(66,-104,-66,-104,-70,-34); c.close_path(); col(c,'fff8e8'); c.fill(); [ell(c,a,b,8,6,'ffd9a0') for a,b in ((-26,-58),(18,-70),(36,-48))]
    c.restore()
def pal(c,x,y,s,t,who,o=0,l=(0,0),arm='down',av=0,ts=None,bow=0,look=0,shut=False,sx=1,rot=0,sq=0,wings=False):
    """Bear ('bear') or Duck ('duck') in a dinosaur costume; y = ground"""
    fn,F,CO=(bear,'b9744a','58b96b') if who=='bear' else (duck,'dfe8f5','ff9a56'); back=sx<0; ts=.8+.12*math.sin(t*2.3+(who=='duck')) if ts is None else ts
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*max(.34,abs(sx))*(1+.05*sq),s*(1-.06*sq)); c.translate(0,-180)
    tail=lambda:(taper(c,(0,140),(ts*110,186),(ts*170,96),30,7,CO),[circ(c,ts*u,v,7,'fff3cf') for u,v in ((96,158),(130,142))] if abs(ts)>.3 else 0)
    if not back: tail()
    q0,e0,f0,m0=K.limb,K.ell,K.face,K.mouth; K.limb=NOP; K.face=K.mouth=NOP
    K.ell=lambda c,x,y,*a,**k:e0(c,x,y-((l[0] if x<0 else l[1])*.62 if y==168 else 0),*a,**k)
    c.save(); c.translate(0,bow*14); c.scale(1,1-.08*bow); c.rectangle(-300,41,600,300); c.clip(); fn(c,t,0); c.restore(); K.limb,K.ell,K.face,K.mouth=q0,e0,f0,m0
    # costume vest
    c.save(); (rr(c,-62,40,124,128,58) if who=='bear' else (c.save(),c.translate(0,108),c.scale(66,62),c.arc(0,0,1,0,2*pi),c.restore())); c.clip(); col(c,CO); c.rectangle(-80,70 if who=='bear' else 66,160,110); c.fill(); ell(c,0,132,40,44,'fff3cf') if not back else None; c.restore()
    if who=='duck' and not back: tri(c,[(-30,56),(30,56),(0,82)],'e84f5f',4)
    if back: tail()
    if wings:
        for q in (-1,1):
            ax,ay=q*190,84-120*av; c.move_to(q*40,64); c.curve_to(q*90,40-60*av,q*150,ay-20,ax,ay); c.curve_to(q*150,ay+60,q*110,150,q*46,150); c.close_path(); col(c,'7ccf6a'); c.fill_preserve(); c.set_line_width(6); col(c,'4fae52'); c.stroke(); limb(c,q*52,84,ax*.86,ay+16,6,'4fae52')
    for q in (-1,1):
        a0=(q*52,84); W=30
        if arm=='sky': p=(q*(78+20*av),132-214*av+4*math.sin(t*6+q))
        elif arm=='up': p=(q*(82+16*av),110-96*av)
        elif arm=='wiggle': p=(q*82,72+20*math.sin(t*15+q))
        elif arm=='flap': p=(q*126,88-74*av)
        elif arm=='wave' and q>0: p=(102+16*math.sin(t*8),4)
        elif arm=='floor': p=(q*(78),132+34*av)
        elif arm=='shh' and q>0: limb(c,52,84,92,72,W,F); a0=(92,72); p=(34,46)
        else: p=(q*78,132)
        if arm=='shh' and q>0: continue
        limb(c,*a0,*p,W,F)
        if who=='bear': circ(c,*p,18,F)
    c.translate(look*8,bow*58); c.rotate(look*.13)
    for a in ((-118,-90,-62) if who=='bear' else (-140,-112,-68,-40)): c.save(); c.rotate(math.radians(a+90)); tri(c,[(-15,-66),(15,-66),(0,-106 if who=='bear' else -100)],CO,9); c.restore()
    SHUT[0]=shut
    if back: 
        K.face=K.mouth=NOP
        if who=='bear': [circ(c,q*56,-52,28,F) for q in (-1,1)]; circ(c,0,0,76,F)
        else: circ(c,0,0,70,'ffffff')
        K.face,K.mouth=f0,m0; [tri(c,[(-13,v+14),(13,v+14),(0,v-18)],CO,7) for v in (-44,-8,28)]
    else: fn(c,t,min(o,1.6),True)
    SHUT[0]=False
    if arm=='shh': limb(c,58,92,84,70,28,F); limb(c,84,70,30,44,26,F); circ(c,22,38,15,F if who=='bear' else 'dfe8f5')
    c.restore()
def ptero(c,x,y,s,t,f,o=0,rot=0,h='ff7f7a',d='e4605e',m='ffc1a6'):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    for q in (-1,1): limb(c,q*22,70,q*30,112,12,'ffb13d')
    for q in (-1,1):
        tx,ty=q*430,-190*f; c.move_to(q*20,-46); c.curve_to(q*150,-90-110*f,q*300,-70-190*f,tx,ty); c.curve_to(q*330,30-90*f,q*290,40-60*f,q*250,96-70*f); c.curve_to(q*200,60-30*f,q*150,70,q*120,110-20*f); c.curve_to(q*90,80,q*60,80,q*26,70); c.close_path(); col(c,m); c.fill()
        c.move_to(q*20,-40); c.curve_to(q*150,-90-110*f,q*300,-70-190*f,tx,ty); c.set_line_width(26); c.set_line_cap(C.LINE_CAP_ROUND); col(c,h); c.stroke()
    ell(c,0,14,62,84,h); ell(c,0,26,40,60,'fff0d6')
    c.translate(0,-104); tri(c,[(-26,-40),(26,-40),(0,-128)],'ffc93c',16); ell(c,0,0,80,70,h); face(c,t,7,42,-12,12,o,'ffb0a0')
    if o>.15: ell(c,0,38+8*min(o,1.6),34,12+9*min(o,1.6),'d9731a')
    ell(c,0,26,44,18,'ffb13d'); [ell(c,q*10,20,3,4,'d9731a') for q in (-1,1)]; c.restore()
# ---- plants and places
def fern(c,x,y,s,h='4fae5a',t=0,k=0,n=7):
    c.save(); c.translate(x,y); c.scale(s,s)
    for j in sorted(range(n),key=lambda j:-abs(j-(n-1)/2)):
        d=j-(n-1)/2; a=d*.36+.03*math.sin(t*1.3+k+j); ln=200-16*abs(d); c.save(); c.rotate(a); c.move_to(0,0); c.curve_to(-46,-ln*.35,-30,-ln*.8,0,-ln); c.curve_to(30,-ln*.8,46,-ln*.35,0,0); c.close_path(); col(c,mh(h,'ffffff',.08+.05*(j%2)) if j%2 else h); c.fill_preserve(); c.set_line_width(4); col(c,mh(h,'20603a',.25)); c.stroke(); c.set_line_cap(C.LINE_CAP_ROUND)
        c.move_to(0,-10); c.line_to(0,-ln*.88)
        for m in range(2,6): v=-ln*m/7; c.move_to(0,v); c.line_to(-15,v-13); c.move_to(0,v); c.line_to(15,v-13)
        c.set_line_width(4); c.stroke(); c.restore()
    c.restore()
def palm(c,x,y,s,t=0,k=0,h='3fa863'):
    c.save(); c.translate(x,y); c.scale(s,s); sw=8*math.sin(t*.9+k); taper(c,(0,0),(10,-190),(34+sw,-360),30,19,'b98558',22)
    for j in range(7): u=j/7+.05; circ(c,2*u*(1-u)*10+u*u*34,-360*u-10*u,5,'9a6a40')
    c.translate(34+sw,-370)
    for j in (0,6,1,5,2,4):
        a=-pi+.12+j*(pi-.24)/6+.04*math.sin(t*1.2+j); ex,ey=190*math.cos(a),120*math.sin(a)+60; c.move_to(0,0); c.curve_to(ex*.3,ey-90,ex*.8,ey-70,ex,ey); c.curve_to(ex*.7,ey-34,ex*.35,ey-40,0,14); c.close_path(); col(c,h if j%2 else mh(h,'ffffff',.16)); c.fill()
    [circ(c,q*16,10,15,'8a5a3c') for q in (-1,1)]; c.restore()
def shroom(c,x,y,s,h='ff7f8f',gl=0):
    c.save(); c.translate(x,y); c.scale(s,s); box(c,-20,-80,40,84,16,'fff3df'); c.move_to(-84,-66); c.curve_to(-80,-160,80,-160,84,-66); c.curve_to(40,-50,-40,-50,-84,-66); c.close_path(); col(c,h); c.fill(); [ell(c,a,b,r,r*.8,'ffffff') for a,b,r in ((-38,-92,12),(8,-114,14),(46,-86,10))]; c.restore()
def hills(c,y,am,per,ph,h,base=1500,x0=-700,x1=2700):
    c.move_to(x0,base)
    for x in range(x0,x1+30,30): c.line_to(x,y-am*math.sin(x/per+ph)-am*.35*math.sin(x/per*2.3+ph*2))
    c.line_to(x1,base); c.close_path(); col(c,h); c.fill()
def vgrad(c,y0,y1,*cs):
    g=C.LinearGradient(0,y0,0,y1); [g.add_color_stop_rgb(i/(len(cs)-1),*hx(h)) for i,h in enumerate(cs)]; c.set_source(g); c.paint()
def sun(c,x,y,r,t,h='ffe27a',ray='fff0b0'):
    c.save(); c.translate(x,y); c.rotate(t*.12); [(c.save(),c.rotate(j*pi/6),box(c,-r*.09,-r*1.55,r*.18,r*.36,r*.09,ray),c.restore()) for j in range(12)]; c.restore(); circ(c,x,y,r,h)
def bloom(c,x,y,s,h,t=0,k=0):
    c.save(); c.translate(x,y); c.rotate(.05*math.sin(t*1.6+k)); c.scale(s,s); limb(c,0,0,0,-92,10,'4b9b4a'); ell(c,26,-36,28,11,'5bb15a',-.5); [circ(c,32*math.cos(j*2*pi/6),-116+32*math.sin(j*2*pi/6),24,h) for j in range(6)]; circ(c,0,-116,22,'ffe27a'); c.restore()
def print3(c,x,y,s,h,a=1):
    c.save(); c.translate(x,y); c.scale(s,s*.5); circ(c,0,0,26); col(c,h,a); c.fill()
    for q in (-1,0,1): c.save(); c.rotate(q*.55); c.translate(0,-40); c.scale(1,1.9); c.arc(0,0,10,0,2*pi); c.restore(); col(c,h,a); c.fill()
    c.restore()
def puff(c,x,y,u,h='ffffff',s=1,seed=0):
    if 0<=u<1:
        for j in range(6): q=(j/5-.5)*2; circ(c,x+q*(60+70*u)*s,y-(6+58*u*(1.15-abs(q)))*s,(24*(1-u)+2)*s*(1-.3*abs(q)),h)
