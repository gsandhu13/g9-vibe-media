from kit import *
# ---- farm animals: origin on the ground under the body, head turned to the viewer
def legs(c,xs,h,w,colr,hoof,t,walk,lift=0,y0=0):
    for i,x in enumerate(xs):
        sw=math.sin(t*9+i*pi*.5*(1 if i%2 else 3))*walk; up=max(0,math.sin(t*9+i*pi*.75))*14*walk
        if lift: up=max(0,math.sin(lift+(i%2)*pi))*52*(1 if i in (1,3) else .6)
        c.save(); c.translate(x+sw*12,-up); box(c,-w/2,-h-30,w,h+30,w*.3,colr); box(c,-w/2,-22,w,22,8,hoof); c.restore()
def nose_mouth(c,y,o,w):
    mouth(c,y,o,w)
def cow(c,t,o=0,walk=0,look=0,tail=1):
    F,D='a8673a','8b5230'
    a=.25*math.sin(t*2.2); c.save(); c.translate(-150,-225); c.rotate(.35+a*tail); limb(c,0,0,-24,95,13,F); ell(c,-27,112,15,24,'5e3720'); c.restore()
    legs(c,(-92,76),84,40,D,'4a2f22',t,walk); legs(c,(-120,108),84,42,F,'5a3a2a',t+.2,walk)
    c.save(); rr(c,-165,-262,320,190,86); col(c,F); c.fill_preserve(); c.clip()
    ell(c,-70,-225,66,48,'fff3e2',.3); ell(c,-128,-120,40,34,'fff3e2'); ell(c,40,-110,58,40,'fff3e2',-.2); c.restore()
    c.save(); c.translate(128,-278+4*math.sin(t*2)); c.rotate(.05*math.sin(t*2)+look*.1)
    for s in (-1,1):
        c.move_to(s*34,-72); c.curve_to(s*52,-84,s*66,-100,s*62,-124); c.curve_to(s*40,-116,s*18,-104,s*12,-84); c.close_path(); col(c,'f6e3bd'); c.fill()
        ell(c,s*98,-34,42,21,F,s*.35); ell(c,s*98,-32,26,11,'f5b9a8',s*.35)
    rr(c,-76,-88,152,170,70); col(c,F); c.fill(); ell(c,0,-40,26,60,'fff3e2'); face(c,t,1,42,-18,11,o,'f08f7c')
    ell(c,0,50,74,46,'f7c3b2')
    for s in (-1,1): ell(c,s*28,36,8,11,'b9705f')
    mouth(c,60,o,24)
    c.restore()
    c.save(); c.translate(128,-172); box(c,-44,-14,88,20,10,'3aa0e8'); circ(c,0,16,20,'ffd23f'); circ(c,0,22,5,'9a6a10'); c.restore()
def pig(c,t,o=0,walk=0,head=False):
    F,D,P='f9a8b8','ee8ea2','f27f98'
    if not head:
        c.save(); c.translate(-150,-150); c.set_line_width(12); c.set_line_cap(C.LINE_CAP_ROUND); col(c,P); c.move_to(8,10); c.curve_to(-34,10,-40,-32,-14,-28); c.curve_to(4,-22,-14,4,-34,-12); c.stroke(); c.restore()
        legs(c,(-70,62),50,38,D,'b8566e',t,walk); legs(c,(-98,92),50,40,F,'b8566e',t+.2,walk); ell(c,-6,-128,156,100,F)
    c.save(); c.translate(92 if not head else 0,-168+4*math.sin(t*2.4+1)); c.rotate(.05*math.sin(t*2.1))
    for s in (-1,1):
        c.move_to(s*28,-74); c.curve_to(s*40,-124,s*92,-118,s*88,-86); c.curve_to(s*86,-62,s*72,-50,s*60,-46); c.close_path(); col(c,F); c.fill(); c.move_to(s*46,-74); c.curve_to(s*56,-100,s*80,-102,s*78,-84); c.close_path(); col(c,P); c.fill()
    ell(c,0,0,94,86,F); face(c,t,2,42,-20,11,o,'f2708c'); ell(c,0,16,40,28,P)
    for s in (-1,1): ell(c,s*14,16,7,11,'b84a66')
    mouth(c,54,o,20); c.restore()
def sheep(c,t,o=0,walk=0,bounce=0):
    F,D,S='c3c8d3','a7adbb','5d6072'
    legs(c,(-62,58),66,30,'4d5060','3c3e4b',t,walk); legs(c,(-86,84),66,32,S,'3c3e4b',t+.2,walk)
    for r,h in ((10,D),(0,F)):
        for k in range(11): a=k*2*pi/11; circ(c,-4+112*math.cos(a),-146+66*math.sin(a)+r,46,h)
        ell(c,-4,-146+r,130,78,h)
    for x,y in ((-70,-160),(-20,-118),(-90,-110),(-30,-190)): c.new_sub_path(); c.arc(x,y,20,.2*pi,1.3*pi); c.set_line_width(6); c.set_line_cap(C.LINE_CAP_ROUND); col(c,D); c.stroke()
    c.save(); c.translate(104,-196+4*math.sin(t*2.2+2)); c.rotate(.05*math.sin(t*2.3+1))
    for s in (-1,1): ell(c,s*84,-4,38,19,S,s*.5); ell(c,s*84,-2,23,10,'f0a9ae',s*.5)
    ell(c,0,10,68,76,'f3e4d6')
    for dx,dy,r in ((-46,-52,32),(0,-70,38),(46,-52,32),(-22,-44,28),(22,-44,28)): circ(c,dx,dy,r,F)
    face(c,t,3,29,2,10,o,'f49aa0'); ell(c,0,34,13,9,'8a5560'); mouth(c,50,o,15); c.restore()
def horse(c,t,o=0,walk=0,dance=0):
    F,D,M='8f5a34','754626','3f2619'
    a=.2*math.sin(t*2); c.save(); c.translate(-140,-300); c.rotate(.3+a); c.move_to(0,-8); c.curve_to(-60,0,-62,90,-34,150); c.curve_to(-14,110,-2,70,14,24); c.close_path(); col(c,M); c.fill(); c.restore()
    legs(c,(-78,66),150,36,D,'2e1c14',t,walk,dance and dance+.6); legs(c,(-108,102),150,38,F,'2e1c14',t+.2,walk,dance)
    for x in (): pass
    box(c,-152,-330,296,168,78,F)
    c.move_to(40,-300); c.line_to(118,-252); c.line_to(176,-420); c.line_to(80,-440); c.close_path(); col(c,F); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_width(30); c.stroke_preserve(); c.fill()
    for k in range(5): ell(c,64-10*k,-456+k*44,30,34,M)
    c.save(); c.translate(134,-446+4*math.sin(t*2+3)); c.rotate(.05*math.sin(t*2.2))
    for s in (-1,1): c.move_to(s*20,-70); c.line_to(s*50,-128); c.line_to(s*62,-58); c.close_path(); col(c,F); c.set_line_width(12); c.stroke_preserve(); c.fill(); c.move_to(s*36,-76); c.line_to(s*48,-108); c.line_to(s*54,-70); c.close_path(); col(c,'d79a78'); c.fill()
    rr(c,-66,-84,132,196,62); col(c,F); c.fill(); ell(c,0,-14,17,58,'fff3e2'); ell(c,0,84,62,46,'d9a57d')
    for dx,dy,r in ((-26,-88,26),(4,-94,30),(30,-84,22),(2,-66,20)): circ(c,dx,dy,r,M)
    face(c,t,4,40,-22,11,o,'e88a6c')
    for s in (-1,1): ell(c,s*24,70,8,11,'7d4a30')
    mouth(c,94,o,22); c.restore()
def pondduck(c,t,o=0,stand=False):
    F,D='ffffff','dfe8f5'
    if stand:
        for s in (-1,1): limb(c,s*26-10,-40,s*26-10,-8,12,'ff9d2e'); ell(c,s*26-2,-6,28,11,'ff9d2e')
    c.move_to(-110,-110); c.curve_to(-176,-130,-176,-178,-164,-186); c.curve_to(-140,-160,-90,-150,-60,-130); c.close_path(); col(c,F); c.fill()
    ell(c,-16,-88,122,66,F); box(c,18,-190,76,120,36,F); ell(c,-42,-92,66,38,D,.12+.12*math.sin(t*6)*(o>.15))
    c.save(); c.translate(58,-212+3*math.sin(t*2.6)); duck(c,t,o,True); c.restore()
def hat(c):
    ell(c,0,-54,104,21,'e0a93f'); c.move_to(-56,-56); c.curve_to(-54,-126,54,-126,56,-56); c.close_path(); col(c,'f2c25a'); c.fill(); box(c,-57,-74,114,18,6,'e84f5f')
def farmer(c,x,y,s,t,o=0,wave=0,arms=0,ear=0,rot=0):
    """Bear in a straw hat and dungarees; y = ground"""
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(s,s); c.translate(0,-180)
    SHUT[0]=False; q0=K.limb; K.limb=lambda *a:None; bear(c,t,0); K.limb=q0
    # dungarees over the body
    c.save(); rr(c,-62,40,124,128,58); c.clip(); col(c,'e8584a'); c.rectangle(-70,40,140,76); c.fill(); col(c,'3f6fc4'); c.rectangle(-70,112,140,70); c.fill(); c.rectangle(-36,82,72,50); c.fill(); c.restore()
    for q in (-1,1): limb(c,q*30,88,q*40,58,11,'3f6fc4'); circ(c,q*28,92,7,'ffd23f')
    if arms:
        for q in (-1,1): limb(c,q*52,82,q*96,18-arms*30,30,'b9744a')
    elif ear:
        limb(c,-54,84,-78,132,30,'b9744a')
    else:
        if wave: limb(c,52,82,102+16*math.sin(t*9),10,30,'b9744a'); limb(c,-54,84,-78,132,30,'b9744a')
        else: [limb(c,q*54,84,q*78,132,30,'b9744a') for q in (-1,1)]
    bear(c,t,o,True); hat(c)
    if ear: limb(c,56,86,112,40,28,'b9744a'); limb(c,112,40,92,-10,28,'b9744a'); circ(c,90,-18,19,'b9744a')
    c.restore()
def chick(c,x,y,s,t,o=0,k=0):
    c.save(); c.translate(x,y); c.scale(s,s); [limb(c,q*12,-14,q*14,0,6,'ff9d2e') for q in (-1,1)]; circ(c,0,-44,36,'ffdf5a'); limb(c,0,-78,6,-92,6,'ffdf5a')
    fl=.4*math.sin(t*12+k)*(o>0); [ell(c,q*34,-42,10,20,'f5c73a',-q*(.4+fl)) for q in (-1,1)]
    [circ(c,q*13,-52,5,'2b2140') for q in (-1,1)]; [ell(c,q*22,-40,6,4,'ffab7a') for q in (-1,1)]; c.move_to(-9,-44); c.line_to(9,-44); c.line_to(0,-32); c.close_path(); col(c,'ff8a2a'); c.fill(); c.restore()
# ---- places
def barn(c,x,y,s,op=0,peek=None,sign=True):
    c.save(); c.translate(x,y); c.scale(s,s); R,DR,Wh='d8493d','bb3a31','fff6ea'
    c.move_to(-280,0); c.line_to(-280,-300); c.line_to(-190,-440); c.line_to(0,-530); c.line_to(190,-440); c.line_to(280,-300); c.line_to(280,0); c.close_path(); col(c,R); c.fill()
    c.set_line_width(5); col(c,DR)
    for k in range(-5,6): c.move_to(k*50,-4); c.line_to(k*50,-300-(5-abs(k))*42 if abs(k)<5 else -300)
    c.stroke()
    c.move_to(-312,-280); c.line_to(-206,-452); c.line_to(0,-552); c.line_to(206,-452); c.line_to(312,-280); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(40); col(c,'6d4a5c'); c.stroke()
    circ(c,0,-400,48,Wh); circ(c,0,-400,37,'ffd978'); c.rectangle(-4,-437,8,74); c.rectangle(-37,-404,74,8); col(c,Wh); c.fill()
    box(c,-136,-262,272,264,10,Wh); c.rectangle(-122,-248,244,248); col(c,'5b2f33'); c.fill()
    if peek: c.save(); c.rectangle(-122,-248,244,248); c.clip(); peek(c); c.restore()
    for q in (-1,1):
        c.save(); c.translate(q*(61+124*op),0); c.rectangle(-61,-248,122,248); col(c,'c23f35'); c.fill(); c.set_line_width(12); col(c,Wh); c.rectangle(-55,-242,110,236); c.move_to(-55,-242); c.line_to(55,-6); c.move_to(55,-242); c.line_to(-55,-6); c.stroke(); c.restore()
    if sign: box(c,-120,-330,240,56,16,'f2c25a'); txt(c,'G9 KIDS',0,-301,42,'ffffff','7a4a2a',.2)
    c.restore()
def bale(c,x,y,s,t,fc=1,o=0,sq=0):
    c.save(); c.translate(x,y); c.scale(s*(1+.12*sq),s*(1-.14*sq)); box(c,-120,-160,240,162,26,'f0c04a'); box(c,-120,-160,240,40,20,'f9d571'); c.set_line_width(5); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'d29f2c')
    r=random.Random(5)
    for k in range(22): a,b=-105+190*r.random(),-118+104*r.random(); c.move_to(a,b); c.line_to(a+18+12*r.random(),b+5*r.random())
    c.stroke()
    for q in (-1,1): c.rectangle(q*82-6,-160,12,162); col(c,'d8664a'); c.fill()
    if fc: c.save(); c.translate(0,-84); face(c,t,5,32,-6,10,o,'f58f5a'); mouth(c,20,o,17); c.restore()
    c.restore()
def fence(c,x0,x1,y,h='ffffff',sh='dfe6ee',s=1):
    for yy in (-92,-46): box(c,x0,y+yy*s,x1-x0,16*s,6,sh)
    x=x0
    while x<=x1: box(c,x-11*s,y-122*s,22*s,126*s,8,h); x+=120*s
def sunflower(c,x,y,s,t,op,o=0,k=0):
    sw=.05*math.sin(t*2+k); c.save(); c.translate(x,y); c.rotate(sw); c.scale(s,s); limb(c,0,0,0,-220,14,'4b9b4a'); ell(c,34,-90,38,16,'5bb15a',-.5); ell(c,-34,-130,38,16,'5bb15a',.5)
    c.translate(0,-240); p=.45+.55*op
    for j in range(14): c.save(); c.rotate(j*2*pi/14); ell(c,0,-62*p,16*p,34*p,'ffcf2b' if j%2 else 'ffbf1f'); c.restore()
    circ(c,0,0,48,'9a6238'); SHUT[0]=op<.6; face(c,t,k,18,-6,7,o,'c97a4c'); SHUT[0]=False; mouth(c,14,o,11); c.restore()
def windmill(c,x,y,s,a):
    c.save(); c.translate(x,y); c.scale(s,s); c.move_to(-90,0); c.line_to(-56,-360); c.line_to(56,-360); c.line_to(90,0); c.close_path(); col(c,'fff3e2'); c.fill(); c.move_to(-76,-360); c.curve_to(-60,-440,60,-440,76,-360); c.close_path(); col(c,'e8584a'); c.fill(); box(c,-28,-90,56,92,24,'8a5a3c'); box(c,-22,-230,44,50,12,'9fdcff')
    c.translate(0,-380); c.rotate(a)
    for k in range(4):
        c.save(); c.rotate(k*pi/2); limb(c,0,0,0,-250,12,'8a5a3c'); box(c,4,-245,58,180,8,'ffffff'); c.set_line_width(4); col(c,'c9d6e6'); [ (c.move_to(4,-245+j*36),c.line_to(62,-245+j*36)) for j in range(1,5)]; c.stroke(); c.restore()
    circ(c,0,0,22,'ffcf2b'); c.restore()
def trough(c,x,y,t,back):
    """a big wooden sink full of mud, with a tap"""
    if back:
        limb(c,x+215,y-60,x+215,y-330,22,'9aa6c4'); limb(c,x+215,y-330,x+120,y-330,22,'9aa6c4'); limb(c,x+120,y-330,x+120,y-296,22,'9aa6c4'); circ(c,x+215,y-350,20,'e8584a')
        ell(c,x,y-150,262,40,'6d4326'); ell(c,x,y-146,240,32,'8a5733')
        u=(t*1.1)%1; ell(c,x+120,y-284+140*u*u,8,11,'7cc8f2')
    else:
        c.move_to(x-262,y-150); c.curve_to(x-240,y-104,x+240,y-104,x+262,y-150); c.line_to(x+226,y+4); c.curve_to(x+150,y+22,x-150,y+22,x-226,y+4); c.close_path(); col(c,'c98a4e'); c.fill()
        c.set_line_width(5); col(c,'a86f38')
        for k in range(-4,5): c.move_to(x+k*54,y-112+abs(k)*3); c.line_to(x+k*47,y+12)
        c.stroke()
        for q in (-1,1): ell(c,x+q*150,y+6,24,16,'a86f38')
        c.move_to(x-255,y-132); c.curve_to(x-230,y-86,x+230,y-86,x+255,y-132); c.set_line_width(16); col(c,'8f98a8'); c.stroke()
        for dx,l in ((-170,44),(-60,66),(70,40),(165,54)): limb(c,x+dx,y-118,x+dx,y-118+l,26,'8a5733')
def tractor(c,x,y,t,spin,puff=1):
    c.save(); c.translate(x,y)
    limb(c,150,-250,150,-330,18,'5b6078')
    for k in range(3): u=(t*.9+k/3)%1; circ(c,150-60*u,-345-70*u,(10+22*u)*puff,'ffffff')
    box(c,20,-250,230,120,30,'ff8a3d'); box(c,20,-168,230,22,6,'ffb27a'); box(c,-160,-190,220,90,24,'ff8a3d'); circ(c,244,-196,17,'fff2b0')
    box(c,-150,-210,90,24,10,'5b6078'); limb(c,30,-240,56,-290,10,'5b6078'); limb(c,34,-302,78,-280,12,'3b4060')
    for wx,r in ((-90,104),(190,66)):
        circ(c,wx,-r,r,'3b4060'); circ(c,wx,-r,r*.56,'ffd23f'); 
        for k in range(5): a=spin*70/r+k*2*pi/5; circ(c,wx+r*.36*math.cos(a),-r+r*.36*math.sin(a),r*.09,'c99a1a')
    c.restore()
def cart(c,x,y,spin,w,back):
    c.save(); c.translate(x,y)
    if back: box(c,-w/2,-210,w,120,12,'a86f38')
    else:
        box(c,-w/2,-172,w,104,12,'d29a5a'); c.set_line_width(5); col(c,'a86f38'); [(c.move_to(-w/2,-172+k*35),c.line_to(w/2,-172+k*35)) for k in (1,2)]; c.stroke(); limb(c,w/2,-90,w/2+90,-90,14,'5b6078')
        for wx in (-w*.3,w*.3):
            circ(c,wx,-54,54,'3b4060'); circ(c,wx,-54,30,'ffd23f'); [circ(c,wx+18*math.cos(spin*1.3+k*2*pi/5),-54+18*math.sin(spin*1.3+k*2*pi/5),5,'c99a1a') for k in range(5)]
    c.restore()
