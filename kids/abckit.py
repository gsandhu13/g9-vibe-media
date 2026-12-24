# ABC Picnic kit: standing/sitting friends with real arms, and 26 alphabet pictures (origin at the bottom centre unless noted).
from dinokit import *
import kidlib as K
LC=['f0433f','ff8a1f','2f9e4f','2f7bea','9a4fd0','e8468a']
lc=lambda ch:LC[(ord(ch)-65)%6]
def fc(c,t,seed,x,y,s=1,o=0,w=15,ex=24,shut=False,ck='ff8f9f'):
    c.save(); c.translate(x,y); c.scale(s,s); SHUT[0]=shut; face(c,t,seed,ex,-8,9,o,ck); SHUT[0]=False; mouth(c,18,o,w); c.restore()
def heart(c,x,y,r,h='ff6f91'):
    if r<1: return
    c.move_to(x,y+r); c.curve_to(x-r*1.6,y-r*.2,x-r*.7,y-r*1.2,x,y-r*.35); c.curve_to(x+r*.7,y-r*1.2,x+r*1.6,y-r*.2,x,y+r); col(c,h); c.fill()
def sparkle(c,x,y,r,h='fff2a8'):
    if r<1: return
    c.move_to(x,y-r)
    for k in range(1,8): q=r*(.3 if k%2 else 1); an=-pi/2+k*pi/4; c.line_to(x+q*math.cos(an),y+q*math.sin(an))
    c.close_path(); col(c,h); c.fill()
# ---- friends
def h_bear(c,t,o): bear(c,t,o,True)
def h_duck(c,t,o): duck(c,t,o,True)
def h_cat(c,t,o):
    F,D='8f9bb8','6f7b9a'
    for s in (-1,1): tri(c,[(s*66,-30),(s*60,-100),(s*14,-62)],F,12); tri(c,[(s*54,-50),(s*52,-82),(s*28,-62)],'ffc9dd',4)
    circ(c,0,0,72,F); [limb(c,x,-66,x*.8,-46,8,D) for x in (-18,0,18)]; ell(c,0,26,34,24,'eef1f8'); face(c,t,6,29,-10,9,o); ell(c,0,12,9,6,'e8628a'); mouth(c,30,o,13); [limb(c,s*48,18+k*12,s*88,12+k*18,4,'eef1f8') for s in (-1,1) for k in (0,1)]
def h_bunny(c,t,o):
    F,P='f3dcc3','ffc0cf'
    for s in (-1,1): ell(c,s*28,-86,19,50,F,s*.2+.03*math.sin(t*2)); ell(c,s*28,-84,9,34,P,s*.2)
    circ(c,0,0,66,F); face(c,t,3,26,-6,9,o); ell(c,0,14,9,6,'e8628a'); mouth(c,29,o,12)
def h_panda(c,t,o):
    B='3a3f55'; [circ(c,s*54,-54,27,B) for s in (-1,1)]; circ(c,0,0,76,'ffffff'); [ell(c,s*30,-8,23,27,B,s*.4) for s in (-1,1)]
    bl=((t+2)%3.7)<.13
    for s in (-1,1):
        if bl: limb(c,s*30-9,-10,s*30+9,-10,5,'ffffff')
        else: circ(c,s*28,-10,11,'ffffff'); circ(c,s*28,-10,8,'2b2140'); circ(c,s*28+2.5,-13,3,'ffffff')
        ell(c,s*52,20,12,8,'ffb0ba')
    ell(c,0,16,12,8,'2b2140'); mouth(c,34,o,14)
HEAD={'bear':(h_bear,'b9744a','8f5433','3aa0e8'),'duck':(h_duck,'ffffff','ff9d2e','e84f5f'),'cat':(h_cat,'8f9bb8','6f7b9a','ffc93c'),'bunny':(h_bunny,'f3dcc3','dcbf9f','8fd06a'),'panda':(h_panda,'3a3f55','3a3f55','ff8a5c')}
def fr(c,x,y,s,t,k,o=0,la='d',ra='d',sit=False,rot=0,look=0,sq=0,hat=None):
    """friend; y = ground. la/ra: 'd','u','w' or a hand point (body units, chest at 0,100)"""
    hd,F,D,S=HEAD[k]; c.save(); c.translate(x,y); c.rotate(rot); c.scale(s*(1+.05*sq),s*(1-.06*sq)); c.translate(0,-150 if sit else -180)
    if not sit: [ell(c,q*32,168,28,16,D) for q in (-1,1)]
    if k=='duck': ell(c,0,108,66,62,F); tri(c,[(-30,56),(30,56),(0,82)],S,6)
    else:
        box(c,-62,40,124,128,56,F if k!='panda' else 'ffffff'); c.save(); rr(c,-62,40,124,128,56); c.clip(); col(c,S); c.rectangle(-70,58,140,62); c.fill(); c.restore()
    if sit: [(ell(c,q*50,140,34,24,D if k!='duck' else 'ff9d2e'),ell(c,q*50,140,17,12,'f3d3ae' if k=='bear' else 'ffffff')) for q in (-1,1) if k!='duck']; [ell(c,q*42,146,30,14,'ff9d2e') for q in (-1,1) if k=='duck']
    A=F if k!='duck' else 'dfe8f5'
    for q,a in ((-1,la),(1,ra)):
        p={'d':(q*78,130),'u':(q*98,14),'w':(q*(100+16*math.sin(t*8)),8)}[a] if isinstance(a,str) else a
        limb(c,q*52,84,*p,30,A); circ(c,*p,18,A)
    c.translate(look*8,0); c.rotate(look*.12); hd(c,t,min(o,1.5)); 
    if hat: hat(c)
    c.restore()
# ---- the 26 pictures (about 300 px tall at scale 1; origin bottom centre)
def apple(c,t=0,o=0):
    c.move_to(0,-250); c.curve_to(60,-290,170,-270,160,-150); c.curve_to(150,-30,70,10,0,-10); c.curve_to(-70,10,-150,-30,-160,-150); c.curve_to(-170,-270,-60,-290,0,-250); c.close_path(); col(c,'f0433f'); c.fill(); ell(c,-92,-190,18,36,'ff9a8f',.35); limb(c,0,-248,10,-306,14,'7a5230'); ell(c,56,-292,46,20,'4cae4f',-.35); fc(c,t,1,0,-130,1.7,o)
def ball(c,t=0,o=0,a=0):
    c.save(); c.translate(0,-130); c.save(); c.rotate(a); 
    for j,h in enumerate(('ff8a1f','ffffff','2f7bea','ffffff','37b24d','ffffff')): c.move_to(0,0); c.arc(0,0,130,j*pi/3,(j+1)*pi/3+.01); c.close_path(); col(c,h); c.fill()
    circ(c,0,0,30,'ffd42e'); c.restore(); c.restore()
def egg(c,t=0,o=0,crack=0):
    """egg in a cup; crack 0..1 opens the top and a chick looks out"""
    if crack>0:
        c.save(); c.translate(0,-150-70*crack); circ(c,0,0,64,'ffdf5a'); limb(c,0,-60,6,-82,9,'ffdf5a'); face(c,t,4,24,-8,8,o,'ffab7a'); c.move_to(-13,6); c.line_to(13,6); c.line_to(0,24); c.close_path(); col(c,'ff8a2a'); c.fill(); c.restore()
    def shell(top):
        c.save(); c.translate(0,-160); c.move_to(0,-150); c.curve_to(80,-150,118,-40,118,20); c.curve_to(118,90,60,130,0,130); c.curve_to(-60,130,-118,90,-118,20); c.curve_to(-118,-40,-80,-150,0,-150); c.close_path(); c.restore()
    zig=lambda y:[(-140+j*28,y+(14 if j%2 else -14)) for j in range(11)]
    if crack<=0: shell(0); col(c,'fff4e0'); c.fill(); ell(c,-56,-230,16,30,'ffffff',.4); fc(c,t,5,0,-176,1.6,o)
    else:
        for up in (0,1):
            c.save(); 
            if up: c.translate(40*crack,-140*crack); c.rotate(.35*crack)
            pts=zig(-175); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; yy=-400 if up else 60; c.line_to(140,yy); c.line_to(-140,yy); c.close_path(); c.clip(); shell(0); col(c,'fff4e0'); c.fill(); c.restore()
    c.move_to(-100,-84); c.curve_to(-90,-20,-50,-22,-34,-16); c.line_to(-34,-10); c.curve_to(-70,-4,-80,0,-80,4); c.line_to(80,4); c.curve_to(80,0,70,-4,34,-10); c.line_to(34,-16); c.curve_to(50,-22,90,-20,100,-84); c.close_path(); col(c,'8fc7f7'); c.fill(); box(c,-108,-96,216,24,12,'6fb0ea')
def frog(c,t=0,o=0,leg=0):
    """leg 0 = sitting, 1 = stretched in the jump"""
    G_,D='6cc65a','4fa845'
    for q in (-1,1): 
        c.move_to(q*60,-60); c.curve_to(q*150,-90+80*leg,q*(150-40*leg),-20+90*leg,q*(110+10*leg),-10+130*leg); c.set_line_width(40); c.set_line_cap(C.LINE_CAP_ROUND); col(c,D); c.stroke(); ell(c,q*(126+10*leg),-8+136*leg,44,16,D)
    ell(c,0,-90,110,90,G_); ell(c,0,-70,74,62,'dff5c2')
    for q in (-1,1): limb(c,q*56,-60,q*(60+70*leg),-10-90*leg,26,G_); ell(c,q*(62+74*leg),-8-96*leg,26,13,G_)
    ell(c,0,-190,120,82,G_)
    for q in (-1,1):
        circ(c,q*62,-262,42,G_); 
        if (t%3.3)<.14: limb(c,q*62-16,-262,q*62+16,-262,6,'2b2140')
        else: circ(c,q*62,-264,28,'ffffff'); circ(c,q*62,-262,17,'2b2140'); circ(c,q*62+5,-269,6,'ffffff')
        ell(c,q*84,-180,17,11,'ff9f9f')
    mouth(c,-176,max(o,.0),44)
def grapes(c,t=0,o=0):
    limb(c,0,-270,8,-330,14,'7a5230'); ell(c,60,-300,54,30,'5bb15a',-.2)
    for r,(n,y) in enumerate(((4,-244),(5,-196),(4,-146),(3,-98),(2,-54),(1,-14))):
        for j in range(n): x=(j-(n-1)/2)*62; circ(c,x,y,40,'7e37b4'); circ(c,x,y,36,'9a4fd0'); ell(c,x-12,y-14,10,6,'cfa3ee',-.6)
    circ(c,0,-168,70,'9a4fd0'); fc(c,t,6,0,-166,1.35,o)
def sunhat(c,s=1):
    c.save(); c.scale(s,s); ell(c,0,0,150,34,'f2c25a'); c.move_to(-84,-4); c.curve_to(-84,-120,84,-120,84,-4); c.close_path(); col(c,'ffd97a'); c.fill(); box(c,-86,-34,172,30,10,'e8468a'); [circ(c,58+14*math.cos(k*1.257),-24+14*math.sin(k*1.257),10,'ffffff') for k in range(5)]; circ(c,58,-24,8,'ffd42e'); c.restore()
SCOOP=['ff9fc0','fff0c2','a5e0b8','b98a63','c5aaf2']
def icecream(c,t=0,o=0,n=1.0,spr=0):
    tri(c,[(-86,-190),(86,-190),(0,6)],'e8b060',16); c.save(); c.move_to(-90,-190); c.line_to(90,-190); c.line_to(0,10); c.close_path(); c.clip(); c.set_line_width(6); col(c,'c98a3c'); [(c.move_to(-200+k*40,-220),c.line_to(0+k*40,20),c.move_to(200-k*40,-220),c.line_to(-k*40,20)) for k in range(9)]; c.stroke(); c.restore()
    for k in range(int(math.ceil(n))):
        q=back(min(1,n-k)); y=-232-k*104; h=SCOOP[k%5]
        if q<=.02: continue
        c.save(); c.translate(0,y); c.scale(q,q); circ(c,0,0,98-6*k,h); [circ(c,-72+j*36,44-(j%2)*6,24,h) for j in range(5)]; 
        if spr: r=random.Random(k); [ (c.save(),c.translate(-60+120*r.random(),-74+60*r.random()),c.rotate(3*r.random()),box(c,-10,-4,20,8,4,LC[j%6]),c.restore()) for j in range(9)]
        if k==0: fc(c,t,7,0,8,1.35,o)
        c.restore()
def jam(c,t=0,o=0):
    box(c,-110,-230,220,234,44,'e6f4fb'); box(c,-96,-190,192,182,34,'e23b5a'); [circ(c,x,y,7,'ffb3bf') for x,y in ((-60,-160),(62,-150),(-70,-50),(56,-40),(10,-28))]; box(c,-118,-278,236,58,20,'ffffff'); c.save(); rr(c,-118,-278,236,58,20); c.clip(); col(c,'ff7f8f'); [c.rectangle(-118+j*48,-278,24,58) for j in range(5)]; c.fill(); c.restore(); box(c,-74,-160,148,110,24,'fff6e4'); fc(c,t,8,0,-108,1.2,o)
def kite(c,x,y,s,t,o=0,rot=.15):
    c.save(); c.translate(x,y); c.rotate(rot+.06*math.sin(t*1.8)); c.scale(s,s)
    for j,(a,b,h) in enumerate((((0,-170),(-120,-20),'ff8a1f'),((0,-170),(120,-20),'ffd42e'),((0,170),(-120,-20),'2f7bea'),((0,170),(120,-20),'37b24d'))): c.move_to(0,-20); c.line_to(*a); c.line_to(*b); c.close_path(); col(c,h); c.fill()
    circ(c,0,-20,62,'ffffff'); fc(c,t,9,0,-20,1.2,o)
    px,py=0,170
    for j in range(1,5): nx,ny=26*math.sin(t*3+j),170+j*44; limb(c,px,py,nx,ny,5,'8a6a5a'); tri(c,[(nx-22,ny-10),(nx+22,ny+10),(nx+22,ny-10),(nx-22,ny+10)],LC[j%6],4); px,py=nx,ny
    c.restore()
def lemon(c,t=0,o=0):
    c.save(); c.translate(0,-130); ell(c,0,0,150,118,'ffe03a'); ell(c,150,0,34,26,'ffe03a'); ell(c,-150,0,30,26,'ffe03a'); ell(c,-62,-66,34,16,'fff6a8',-.5); [circ(c,a,b,4,'eec41f') for a,b in ((90,-50),(104,30),(-104,40),(-20,84),(50,76))]; ell(c,-20,-128,54,20,'5bb15a',-.3); fc(c,t,10,0,0,1.75,o); c.restore()
def moonp(c,x,y,r,t,o=0):
    c.save(); c.translate(x,y); g=C.RadialGradient(0,0,r*.6,0,0,r*2.1); g.add_color_stop_rgba(0,1,.95,.7,.55); g.add_color_stop_rgba(1,1,.95,.7,0); c.set_source(g); c.arc(0,0,r*2.1,0,2*pi); c.fill(); s=r/100; c.scale(s,s); circ(c,0,0,100,'ffeeb0'); [circ(c,a,b,q,'f6dc8e') for a,b,q in ((-62,-34,11),(62,40,13),(60,-40,8),(-46,60,9))]; fc(c,t,11,0,2,1.3,o); c.restore()
def nestp(c,t=0,o=0):
    limb(c,-330,20,330,-6,40,'9a6640'); limb(c,200,0,290,-90,20,'9a6640'); [ell(c,a,b,42,20,'63b86c',r) for a,b,r in ((-280,-26,.5),(290,-100,-.6),(250,-60,.4),(-310,46,-.3))]
    for j,(x,h) in enumerate(((-84,'8fc7f7'),(0,'ffb35c'),(84,'ff9fb8'))):
        y=-130-10*abs(math.sin(t*6+j)); circ(c,x,y,50,h); limb(c,x,y-46,x+6,y-64,7,h); [circ(c,x+q*17,y-8,6.5,'2b2140') for q in (-1,1)]; [ell(c,x+q*30,y+8,8,5,'ff8f9f') for q in (-1,1)]; op=4+16*max(0,o)*(.5+.5*math.sin(t*9+j*2)); tri(c,[(x-14,y+4),(x+14,y+4),(x,y-8)],'ff8a2a',3); tri(c,[(x-12,y+6),(x+12,y+6),(x,y+8+op)],'e87418',3)
    c.move_to(-180,-104); c.curve_to(-160,30,160,30,180,-104); c.curve_to(90,-80,-90,-80,-180,-104); c.close_path(); col(c,'b98048'); c.fill(); r=random.Random(3); c.set_line_width(7); c.set_line_cap(C.LINE_CAP_ROUND)
    for j in range(24): a=-140+280*r.random(); b=-70+58*r.random()*(1-(a/170)**2); c.move_to(a-24,b+6); c.line_to(a+24,b-8*r.random()); col(c,('d9a868','9a6a3c')[j%2]); c.stroke()
def orange(c,t=0,o=0):
    circ(c,0,-140,140,'ff8f1f'); ell(c,-58,-212,34,20,'ffb765',-.7); [circ(c,a,b,4,'e87510') for a,b in ((80,-60),(-90,-80),(30,-30),(96,-180))]; limb(c,0,-272,4,-300,14,'7a5230'); ell(c,48,-294,46,19,'4cae4f',-.35); fc(c,t,12,0,-136,1.8,o)
def queen(c,t=0,o=0,wave=0):
    c.move_to(-60,-220); c.curve_to(-90,-120,-150,-40,-160,4); c.line_to(160,4); c.curve_to(150,-40,90,-120,60,-220); c.close_path(); col(c,'9a4fd0'); c.fill(); [circ(c,-128+j*51,-6,24,'c79af0') for j in range(6)]; box(c,-62,-150,124,20,10,'ffd42e')
    limb(c,-62,-196,-112,-120,30,'8c5a3c'); a=(112+14*math.sin(t*7),-270) if wave else (112,-120); limb(c,62,-196,*a,30,'8c5a3c'); circ(c,*a,18,'8c5a3c'); circ(c,-112,-120,18,'8c5a3c'); [circ(c,q*52,-204,26,'c79af0') for q in (-1,1)]
    [circ(c,dx,dy,r,'3a2a30') for dx,dy,r in ((-66,-290,46),(66,-290,46),(-50,-346,48),(50,-346,48),(0,-370,50),(-74,-240,30),(74,-240,30))]; circ(c,0,-290,74,'a26a47'); c.save(); c.arc(0,-290,74,pi*1.08,pi*1.92); c.close_path(); col(c,'3a2a30'); c.fill(); c.restore(); fc(c,t,13,0,-278,1.1,o,ck='e8736a')
    c.move_to(-66,-366); c.line_to(-76,-452); c.line_to(-36,-410); c.line_to(0,-470); c.line_to(36,-410); c.line_to(76,-452); c.line_to(66,-366); c.close_path(); col(c,'ffd42e'); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(10); c.stroke_preserve(); c.fill(); [circ(c,a,b,9,h) for a,b,h in ((-76,-454,'f0433f'),(0,-472,'2f7bea'),(76,-454,'f0433f'),(0,-390,'f0433f'),(-38,-386,'37b24d'),(38,-386,'37b24d'))]
RB=['f0433f','ff8f1f','ffd42e','4cb848','3f78e8','7a4fd0']
def rainbow(c,x,y,r0,w,frac):
    for k,h in enumerate(RB): c.new_sub_path(); c.arc(x,y,r0-k*w,pi,pi+pi*max(.001,frac)); c.set_line_width(w+1); c.set_line_cap(C.LINE_CAP_BUTT); col(c,h); c.stroke()
def sunp(c,x,y,r,t,o=0,big=0):
    c.save(); c.translate(x,y); c.save(); c.rotate(t*.25); [(c.save(),c.rotate(j*pi/6),tri(c,[(-r*.16,-r*1.16),(r*.16,-r*1.16),(0,-r*(1.42+.12*big))],'ffb81f',8),c.restore()) for j in range(12)]; c.restore(); circ(c,0,0,r,'ffd42e'); c.scale(r/100,r/100); fc(c,t,14,0,0,1.5,o,ck='ff9a4a'); c.restore()
def treep(c,x,y,s,t=0,o=0,fruit=True,fcs=True,sw=0):
    c.save(); c.translate(x,y); c.rotate(sw); c.scale(s,s); c.move_to(-56,6); c.curve_to(-34,-60,-36,-130,-40,-200); c.line_to(40,-200); c.curve_to(36,-130,34,-60,56,6); c.close_path(); col(c,'9a6640'); c.fill()
    [circ(c,dx,dy,r,'3f9f55') for dx,dy,r in ((-130,-250,90),(130,-250,90),(-84,-350,96),(84,-350,96),(0,-410,90),(0,-270,120))]; [circ(c,dx,dy,r,'55b567') for dx,dy,r in ((-96,-290,66),(70,-360,66),(110,-270,54),(-24,-400,54),(0,-270,84))]
    if fruit: [(circ(c,a,b,19,'f0433f'),ell(c,a-6,b-7,5,4,'ffb0a8')) for a,b in ((-150,-236),(-104,-370),(20,-444),(118,-366),(158,-240))]
    if fcs: fc(c,t,15,0,-280,1.7,o)
    c.restore()
def umbrella(c,x,y,s,h1='e8468a',h2='ffd1e2'):
    c.save(); c.translate(x,y); c.scale(s,s); limb(c,0,-300,0,-30,14,'7a5230'); c.new_sub_path(); c.arc(-24,-26,24,0,pi); c.set_line_width(14); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'7a5230'); c.stroke()
    c.save(); c.translate(0,-300); c.move_to(-300,40); c.curve_to(-280,-170,-120,-230,0,-230); c.curve_to(120,-230,280,-170,300,40); 
    for j in range(4): x0=300-j*150; c.curve_to(x0-40,4,x0-110,4,x0-150,40)
    c.close_path(); c.clip_preserve(); col(c,h1); c.fill()
    for q in (-1,1): c.move_to(0,-230); c.curve_to(q*70,-160,q*150,-60,q*150,60); c.line_to(q*300,60); c.curve_to(q*290,-60,q*180,-190,0,-230); c.close_path(); col(c,h2 if 1 else h1); c.fill()
    c.restore(); limb(c,0,-528,0,-552,12,'7a5230'); c.restore()
def van(c,x,y,s,t,spin,o=0):
    c.save(); c.translate(x,y); c.scale(s,s); b=3*math.sin(t*10)*(abs(spin)>.01); c.translate(0,b); rr(c,-230,-270,440,226,50); col(c,'35b6c9'); c.fill_preserve(); c.save(); c.clip(); col(c,'fff4dc'); c.rectangle(-230,-170,440,30); c.fill(); c.restore(); box(c,170,-160,70,116,26,'35b6c9')
    for xx,w in ((-196,110),(-66,110),(66,120)): box(c,xx,-246,w,72,18,'d6f3ff')
    for xx,k in ((-141,h_bear),(-11,h_duck)): c.save(); rr(c,xx-55,-246,110,72,18); c.clip(); c.translate(xx,-196); c.scale(.55,.55); k(c,t,o); c.restore()
    c.save(); rr(c,66,-246,120,72,18); c.clip(); c.translate(126,-196); c.scale(.55,.55); h_cat(c,t,o); c.restore()
    circ(c,226,-110,15,'fff2b0'); box(c,-250,-64,500,24,12,'cfd8e6'); box(c,-150,-306,240,40,14,'f0c04a'); [limb(c,-120+k*60,-300,-120+k*60,-272,6,'c98a3c') for k in range(4)]; c.translate(0,-b)
    for wx in (-136,136): circ(c,wx,-44,48,'3b4060'); circ(c,wx,-44,24,'eef1f8'); [circ(c,wx+14*math.cos(spin+j*2*pi/5),-44+14*math.sin(spin+j*2*pi/5),4,'8f9cc0') for j in range(5)]
    c.restore()
def whale(c,x,y,s,t,o=0,sp=1,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s)
    if sp>.02:
        for q in (-1,1): c.move_to(-60,-210); c.curve_to(-60,-210-150*sp,-60+q*90,-210-170*sp,-60+q*110,-210-60*sp); c.set_line_width(24); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'bfe9ff'); c.stroke()
        for j in range(5): u=(t*1.3+j/5)%1; circ(c,-60+(j-2)*50*u*1.2,-230-150*sp*math.sin(pi*u*.8),9,'e6f7ff')
    c.move_to(150,-90); c.curve_to(230,-100,260,-170,250,-230); c.curve_to(270,-250,300,-250,330,-230); c.curve_to(300,-190,280,-60,140,-10); c.close_path(); col(c,'3f86d8'); c.fill(); [ell(c,300+q*42,-236,52,24,'3f86d8',q*.5) for q in (-1,1)]
    c.move_to(-220,-70); c.curve_to(-220,-240,120,-240,200,-90); c.curve_to(200,20,-220,40,-220,-70); c.close_path(); col(c,'4f9bee'); c.fill(); c.save(); c.move_to(-220,-70); c.curve_to(-220,-240,120,-240,200,-90); c.curve_to(200,20,-220,40,-220,-70); c.close_path(); c.clip(); ell(c,-70,30,200,80,'dff1ff'); c.restore(); ell(c,40,-30,56,24,'3f86d8',.5); fc(c,t,16,-96,-96,1.5,o,ex=36,w=18); c.restore()
def parcel(c,t,open_=0,o=0):
    """box with an X that jumps out; origin bottom centre"""
    if open_>0:
        y=-200-190*open_; c.save(); c.translate(0,y); c.rotate(.06*math.sin(t*5)); txt(c,'X',0,0,330,'2f7bea','ffffff',.16); fc(c,t,17,0,0,1.0,o,ex=19); c.restore()
        for q in (-1,1): c.save(); c.translate(q*170,-220); c.rotate(q*2.2*open_); c.move_to(0,0); c.line_to(-q*165,0); c.line_to(-q*150,26); c.line_to(0,20); c.close_path(); col(c,'d9a868'); c.fill(); c.restore()
    box(c,-180,-222,360,226,12,'e0b074'); c.rectangle(-22,-222,44,226); col(c,'f6dcae'); c.fill()
    if open_<=0: box(c,-186,-236,372,34,10,'cc9853')
    box(c,-160,-180,104,64,6,'ffffff'); [limb(c,-146,-164+k*16,-76-k*14,-164+k*16,5,'9aa6c4') for k in range(3)]; box(c,86,-190,70,78,4,'ffffff'); box(c,93,-183,56,64,3,'8fd0a8'); heart(c,121,-152,18)
    txt(c,'X',0,-80,110,'f0433f','ffffff',.2)
def yoyo(c,x,y,r,a,o=0,t=0):
    c.save(); c.translate(x,y); circ(c,0,0,r,'e8468a'); circ(c,0,0,r*.8,'ff8fb8'); c.save(); c.rotate(a); [circ(c,r*.6*math.cos(j*pi/3),r*.6*math.sin(j*pi/3),r*.09,'ffffff') for j in range(6)]; c.restore(); circ(c,0,0,r*.48,'ffd42e'); fc(c,t,18,0,0,r/110,o); c.restore()
def zoo(c,t,o=0,up=1):
    G1='37a35a'
    # animals behind the fence
    y=60*(1-up); c.save(); c.translate(0,y)
    c.save(); c.translate(-150,-250); taper(c,(0,230),(0,60),(0,-40),36,30,'ffc94d'); [ell(c,a,b,12,15,'d98a2e') for a,b in ((-12,60),(14,110),(-10,160),(12,20))]; [limb(c,q*20,-140,q*24,-176,9,'d98a2e') for q in (-1,1)]; [circ(c,q*24,-180,11,'b06a20') for q in (-1,1)]; [ell(c,q*70,-104,28,13,'ffc94d',-q*.4) for q in (-1,1)]; ell(c,0,-90,56,62,'ffc94d'); ell(c,0,-60,46,32,'ffe9b8'); fc(c,t,20,0,-88,1.1,o); c.restore()
    c.save(); c.translate(150,-170); [ell(c,q*92,-10,56,66,'9fb0cc',q*.1) for q in (-1,1)]; [ell(c,q*92,-6,36,46,'f5c3cf',q*.1) for q in (-1,1)]; circ(c,0,0,76,'b3c2da'); taper(c,(0,16),(0,80),(34+10*math.sin(t*3),96),25,13,'b3c2da'); [ell(c,q*50,22,13,8,'ff9fae') for q in (-1,1)]; [ (circ(c,q*30,-14,10,'2b2140'),circ(c,q*30+3,-18,3.5,'ffffff')) for q in (-1,1)]; c.restore(); c.restore()
    for k in range(-4,5): box(c,k*62-11,-150,22,154,10,'ffffff')
    [box(c,-262,yy,524,18,8,'ffffff') for yy in (-120,-56)]
    [box(c,q*290-20,-430,40,434,14,'b9744a') for q in (-1,1)]; box(c,-330,-476,660,96,30,G1)
    [txt(c,ch,(j-1)*120,-428,104,('ffd42e','ffffff','ffd42e')[j],'1f6e3a',.18) for j,ch in enumerate('ZOO')]
# ---- picnic things
def blanket(c,x0,x1,y0,y1,h='ff8f8f',k0=.07):
    w=x1-x0; sk=w*k0; path=lambda:(c.move_to(x0+sk,y0),c.line_to(x1-sk,y0),c.line_to(x1,y1),c.line_to(x0,y1),c.close_path()); path(); col(c,'fff7ef'); c.fill_preserve(); c.save(); c.clip(); n=int(w//110)
    for j in range(n): 
        if j%2==0: c.move_to(x0+sk+(w-2*sk)*j/n,y0); c.line_to(x0+sk+(w-2*sk)*(j+1)/n,y0); c.line_to(x0+w*(j+1)/n,y1); c.line_to(x0+w*j/n,y1); c.close_path(); col(c,h,.45); c.fill()
    m=4
    for j in range(m):
        if j%2: c.rectangle(x0,y0+(y1-y0)*j/m,w,(y1-y0)/m); col(c,h,.45); c.fill()
    c.restore()
def basket(c,x,y,s,front=True,fill=0,t=0):
    c.save(); c.translate(x,y); c.scale(s,s)
    if not front: c.new_sub_path(); c.arc(0,-150,150,pi,2*pi); c.set_line_width(24); col(c,'a8703a'); c.stroke(); ell(c,0,-150,184,38,'8a5a30')
    else:
        c.move_to(-186,-152); c.curve_to(-120,-118,120,-118,186,-152); c.line_to(154,0); c.curve_to(100,14,-100,14,-154,0); c.close_path(); col(c,'cf955a'); c.fill_preserve(); c.save(); c.clip(); c.set_line_width(8); col(c,'a8703a')
        for j in range(5):
            for k in range(-7,8): c.move_to(k*52+(26 if j%2 else 0)-18,-122+j*30); c.line_to(k*52+(26 if j%2 else 0)+18,-122+j*30)
        c.stroke(); c.restore(); c.move_to(-186,-152); c.curve_to(-120,-118,120,-118,186,-152); c.set_line_width(20); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'a8703a'); c.stroke(); tri(c,[(-70,-128),(70,-128),(0,-56)],'ff8f8f',8); heart(c,0,-104,16,'ffffff')
    c.restore()
