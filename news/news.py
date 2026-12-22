import json,sys,math
import cine as K
from cine import *
import geopandas as gpd
W,H=1920,1080
J=json.load(open('say.json')); B={j['id']:(j['a'],j['b']) for j in J}; SUB=[s for j in J for s in j['sub']]; END=J[-1]['b']+2.2
def at(id,ph):
    j=next(x for x in J if x['id']==id); pos=0
    full=' '.join(s[0] for s in j['sub']); i=full.index(ph)
    for t,a,b in j['sub']:
        if i<pos+len(t)+1: return a+(b-a)*(i-pos)/(len(t)+1)
        pos+=len(t)+1
E5=lambda x:1-(1-min(1,max(0,x)))**4
def back(x): x=min(1,max(0,x)); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def on(t,s,d=.5): return ez((t-s)/d)
def pop(t,s,d=.55): return max(0,back((t-s)/d)) if t>s else 0
F={'sans':'Inter','black':'Inter Black','hand':'Caveat','punch':'Anton','title':'Fraunces Black','round':'Baloo 2 ExtraBold'}
for l in subprocess.run("fc-scan -f '%{family}|%{style}\n' fonts/*.ttf",shell=True,capture_output=True,text=True).stdout.splitlines(): pass
def fnt(c,f,s): c.select_font_face(FAM[f][0],C.FONT_SLANT_NORMAL,FAM[f][1]); c.set_font_size(s)
FAM=json.load(open('fam.json')); FAM={k:(v[0],v[1]) for k,v in FAM.items()}
def tw(c,s,f,z): fnt(c,f,z); return c.text_extents(s)[4]
def T(c,s,x,y,z,h,f='sans',al='l',a=1,rot=0,maxw=None):
    if a<=.01: return
    while maxw and tw(c,s,f,z)>maxw: z-=1
    fnt(c,f,z); w=c.text_extents(s)[4]; c.save(); c.translate(x,y); c.rotate(rot); c.move_to({'l':0,'m':-w/2,'r':-w}[al],0); col(c,h,a); c.show_text(s); c.restore(); c.new_path(); return z
def wrap(c,s,f,z,w):
    o=['']; fnt(c,f,z)
    for x in s.split():
        y=(o[-1]+' '+x).strip()
        if c.text_extents(y)[4]>w and o[-1]: o.append(x)
        else: o[-1]=y
    return o
def rr(c,x,y,w,h,r): c.new_sub_path(); c.arc(x+w-r,y+r,r,-1.571,0); c.arc(x+w-r,y+h-r,r,0,1.571); c.arc(x+r,y+h-r,r,1.571,3.1416); c.arc(x+r,y+r,r,3.1416,4.712); c.close_path()
def box(c,x,y,w,h,r,fill,a=1,st=None,sw=4,sh=.25,sd=10):
    if sh:
        for k in (3,2,1): rr(c,x-k*3,y+sd-k*2,w+k*6,h+k*4,r+k*3); c.set_source_rgba(0,0,0,sh*a/3.2); c.fill()
    rr(c,x,y,w,h,r); col(c,fill,a); c.fill_preserve() if st else c.fill()
    if st: col(c,st,a); c.set_line_width(sw); c.stroke()
def scaled(c,x,y,k,fn,rot=0):
    if k<=.01: return
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(k,k); fn(); c.restore()
def cached(fn,fmt=C.FORMAT_ARGB32,_c={}):
    if fn not in _c: s=C.ImageSurface(fmt,W,H); fn(C.Context(s)); s.flush(); _c[fn]=s
    return _c[fn]
def blit(c,s,x=0,y=0,a=1): c.set_source_surface(s,x,y); c.paint_with_alpha(a)
# ---- shared overlay ----
NAMES={'5':'UN LEADERSHIP','4':'AI CHIPS','3':'US-ISRAEL TALKS','2':'CRIMEAN BRIDGE','1':'IRAN AND THE US'}
SRC={'5':'UN News, Al Jazeera','4':"AP, Forbes, Tom's Hardware",'3':'AP, Reuters, CBS News, CNBC','2':'BBC, RTÉ, Euronews','1':'AP, Axios, The National'}
ACC={'5':'2f7d6b','4':'ff3d8b','3':'3a4a63','2':'e08a3c','1':'d9601a','i':'d4142a','o':'d4142a'}
def seg(t):
    for k,j in enumerate(J):
        n=J[k+1]['a'] if k+1<len(J) else END+9
        if t<n-(.45 if k+1<len(J) and J[k+1]['id'][0]!=j['id'][0] else 0): return j['id'][0]
def story_start(s): return next(j['a'] for j in J if j['id'][0]==s)
def overlay(c,t,s):
    box(c,56,46,232,66,8,'d4142a',sh=.2); T(c,'G9 NEWS',172,95,44,'ffffff','black','m',maxw=205); box(c,292,46,246,66,8,'14161f',sh=.2); T(c,'DEC 22, 2026',415,90,30,'ffffff','sans','m')
    if s in NAMES:
        k=E5((t-story_start(s)-2.2)/.6); w=tw(c,NAMES[s],'black',34)+118
        if k>0: c.save(); c.rectangle(542,30,w*k+30,110); c.clip(); box(c,542,46,w,66,8,'ffffff',sh=.2); box(c,550,54,62,50,6,ACC[s],sh=0); T(c,s,581,93,40,'ffffff','black','m'); T(c,NAMES[s],630,92,34,'14161f','black'); c.restore()
        T(c,'Sources: '+SRC[s],1864,1056,24,'ffffff','sans','r',.0)
    for x,a,b in SUB:
        if a-.05<=t<b-.02:
            z=48; w=tw(c,x,'sans',z)+72; box(c,960-w/2,958,w,84,14,'10121a',.86,sh=0); T(c,x,960,1016,z,'ffffff','sans','m')
_lgs=None
def logo2(c):
    global _lgs
    if _lgs is None: _lgs=C.ImageSurface.create_from_png('logo.png')
    s=92/_lgs.get_height(); w=_lgs.get_width()*s; box(c,1864-w-36,36,w+36,112,12,'14161f',.82,sh=0); c.save(); c.translate(1864-w-18,46); c.scale(s,s); c.set_source_surface(_lgs,0,0); c.paint(); c.restore()
def numcard(c,t,s,title,sk):
    """big number title at the start of each story"""
    a=story_start(s); k=pop(t,a-.35,.6); o=on(t,a+3.0,.4)
    if k>0 and o<1:
        c.save(); c.translate(960-1500*ez(o),0); scaled(c,0,470,k,lambda:(box(c,-620,-190,1240,380,sk['r'],sk['card'],1,sk.get('st'),6),box(c,-580,-150,270,300,sk['r'],ACC[s],sh=0),T(c,'#'+s,-445,55,190,'ffffff','black','m',maxw=240),[T(c,l,-265,(-30 if len(title)>1 else 25)+i*100,86,sk['ink'],sk['f'],maxw=860) for i,l in enumerate(title)])); c.restore()
def cards(c,t,s,sk,f,g,fb,gb):
    """the two sides. fb/gb = [(time, text)]"""
    a,b=B[f][0]-.15,B[s+'w'][0]-.55; k0=on(t,a,.45)*(1-on(t,b,.4))
    if k0<=0: return
    c.set_source_rgba(*hx(sk['dim']),.55*k0); c.paint()
    for i,(ttl,L,ac,st) in enumerate((('THE CASE FOR',fb,sk['yes'],a),('THE CASE AGAINST',gb,sk['no'],B[g][0]-.15))):
        k=E5((t-st)/.7)*1
        if k<=0: continue
        x=110+i*870; y=205+(1-k)*700+(1-(1-on(t,b,.4)))*900; act=1 if (i==0)==(t<B[g][0]-.15) else .0
        box(c,x,y,830,690,sk['r'],sk['card'],1,sk.get('st') or (ac if act else None),6); rr(c,x,y,830,118,sk['r']); col(c,ac); c.fill(); c.rectangle(x,y+60,830,58); c.fill()
        m=x+72,y+59; c.set_line_width(13); col(c,sk.get('hd','ffffff')); c.set_line_cap(C.LINE_CAP_ROUND)
        if i==0: c.move_to(m[0]-22,m[1]); c.line_to(m[0]+22,m[1]); c.move_to(m[0],m[1]-22); c.line_to(m[0],m[1]+22)
        else: c.move_to(m[0]-22,m[1]); c.line_to(m[0]+22,m[1])
        c.stroke(); T(c,ttl,x+128,y+82,62,sk.get('hd','ffffff'),sk['f'],maxw=670); yy=y+205; z=sk.get('z',46)
        for q,tx in L:
            e=on(t,q-.15,.4); ls=wrap(c,tx,sk['b'],z,700)
            c.arc(x+58,yy-15,10,0,7); col(c,ac,e); c.fill()
            for l in ls: T(c,l,x+88+(1-e)*30,yy,z,sk['ink'],sk['b'],a=e); yy+=z*1.22
            yy+=30
def chips(c,t,L,y,sk,tag='WORLD IMPACT',x0=960):
    k=pop(t,L[0][0]-.5,.5)
    if k>0: scaled(c,x0,190,k,lambda:(box(c,-230,-42,460,84,42,sk['tag'],sh=.3),T(c,tag,0,18,46,sk.get('hd','ffffff'),'black','m',maxw=400)))
    n=len(L); w=min(540,1700/n); 
    for i,(q,a,b_) in enumerate(L):
        k=pop(t,q-.1,.5); x=x0+(i-(n-1)/2)*(w+26)
        scaled(c,x,y,k,lambda:(box(c,-w/2,-78,w,156,sk['r'],sk['card'],1,sk.get('st'),5),T(c,a,0,-8 if b_ else 18,50,sk['ink'],sk['f'],'m',maxw=w-40),T(c,b_,0,48,34,sk['ink'],sk['b'],'m',.85,maxw=w-40)))
# ================= 5: paper cut-out =================
PAP=dict(r=10,card='fffaf0',ink='2b2a33',f='round',b='round',yes='2f7d6b',no='c4513a',dim='3a3026',tag='c4513a',z=58)
def paper_bg(c):
    c.set_source_rgb(*hx('cfe0dd')); c.paint()
    for i,(y,h) in enumerate(((150,'b9d3cf'),(270,'a3c4c0'),(400,'8bb3b0'))):
        for k in (3,2,1,0):
            c.move_to(-20,H); [c.line_to(x,y+46*math.sin(x/230+i*1.7)+16*math.sin(x/90+i)+k*5) for x in range(-20,W+40,20)]; c.line_to(W+20,H); c.close_path()
            if k: c.set_source_rgba(0,0,0,.05)
            else: col(c,h)
            c.fill()
    r=np.random.default_rng(4)
    for _ in range(5000): x,y,l=r.uniform(0,W),r.uniform(0,H),r.uniform(3,12); a=r.uniform(0,3.1); c.move_to(x,y); c.line_to(x+l*math.cos(a),y+l*math.sin(a)); c.set_line_width(1); c.set_source_rgba(1,1,1,.13) if r.random()<.5 else c.set_source_rgba(0,0,0,.05); c.stroke()
def bust(c,x,y,s,h,skin):
    def b(dx,dy,m):
        for f,cc in ((lambda:(c.move_to(x-46*s+dx,y+60*s+dy),c.curve_to(x-46*s+dx,y+2*s+dy,x+46*s+dx,y+2*s+dy,x+46*s+dx,y+60*s+dy),c.close_path()),h),(lambda:c.arc(x+dx,y-20*s+dy,24*s,0,7),skin)):
            c.new_path(); f(); c.set_source_rgba(0,0,0,.18) if m else col(c,cc); c.fill()
    b(5,7,1); b(0,0,0)
def seat(i): u=(i-7)/7; return 960+u*790, 640-150*(1-u*u)+0
def s5(c,t):
    blit(c,cached(paper_bg)); C5=['3b5b8c','a5553f','4c7a4a','7a4c7a','b98a3a']; SK=['8d5a3c','e8b48c','c68a5e','5d3b28','f0c8a4']
    imp=t>B['5w'][0]-.5; a=B['5w'][0]
    for i in range(15):
        x,y=seat(i); k=pop(t,18.6+i*.06,.5); lit=imp and t>at('5w','nine of')+ (i*.12) and i<9; y+=3*math.sin(t*1.3+i)
        def d(i=i,lit=lit): bust(c,0,0,1.0,'3f9a5f' if lit else C5[i%5],SK[(i*3)%5])
        scaled(c,x,y+(130 if imp else 0),k*(1.0+(.12 if lit else 0)),d)
    dy=130 if imp else 0
    for k,h in ((6,None),(0,'c98d55')):
        c.move_to(110,760+dy+k); c.curve_to(420,560+dy+k,1500,560+dy+k,1810,760+dy+k); c.line_to(1810,1100+dy); c.line_to(110,1100+dy); c.close_path(); c.set_source_rgba(0,0,0,.25) if h is None else col(c,h); c.fill()
    c.move_to(110,775+dy); c.curve_to(420,575+dy,1500,575+dy,1810,775+dy); c.set_line_width(12); col(c,'e0ab74'); c.stroke()
    if not imp:
        k=pop(t,at('5a','temporary')-.2)
        def chair(): box(c,-90,-250,180,230,30,'d4142a'); box(c,-66,-226,132,170,20,'e9485a',sh=0); box(c,-120,-40,240,64,20,'b01022'); box(c,-150,20,300,60,8,'fffaf0'); T(c,'SECRETARY-GENERAL',0,60,28,'2b2a33','black','m',maxw=280)
        scaled(c,960,800,k,chair)
        k=pop(t,at('5b','December')-.3); fl=on(t,B['5c'][0]-.5,.4); k*=1-fl
        def cal(): box(c,-120,-130,240,260,10,'fffaf0'); c.rectangle(-120,-130,240,66); col(c,'d4142a'); c.fill(); T(c,'DEC',0,-80,46,'ffffff','black','m'); T(c,'31',0,75,150,'2b2a33','black','m')
        scaled(c,330,340,k,cal,-.06)
        k=pop(t,at('5b','eleven')-.3)*(1-fl); n=min(11,max(1,int((t-at('5b','eleven'))*4.5)+1))
        def bal(): box(c,-170,-130,340,260,10,'fffaf0'); T(c,'VOTING ROUND',0,-72,38,'2b2a33','black','m'); T(c,str(n),0,70,150,'c4513a','black','m'); T(c,'no agreement' if n==11 else '',0,114,34,'2b2a33','round','m')
        scaled(c,1560,350,k,bal,.05)
        k=pop(t,at('5c','Catherine')-.2)
        def nm(): box(c,-430,-110,860,215,12,'fffaf0'); c.rectangle(-430,-110,20,215); col(c,'2f7d6b'); c.fill(); T(c,'Catherine Pollard, Guyana',0,-30,58,'2b2a33','round','m',maxw=780); T(c,'Recommended as caretaker, Jan 1 to Feb 28',0,34,38,'2b2a33','round','m',maxw=780); T(c,'General Assembly approval still needed',0,84,34,'c4513a','round','m',on(t,at('5c','The General')))
        scaled(c,960,320,k*(1-on(t,B['5f'][0]-.4,.3)),nm)
    else:
        chips(c,t,[(at('5w','short'),'Money','UN budget crisis'),(at('5w','its most'),'Division','big powers split'),(at('5w','nine'),'9 of 15 votes','and no veto')],350,PAP)
        k=pop(t,at('5w','no veto')-.05,.35)
        scaled(c,1480,840,k,lambda:(rr(c,-170,-62,340,124,14),c.set_line_width(12),col(c,'d4142a'),c.stroke(),T(c,'NO VETO',0,28,72,'d4142a','black','m',maxw=300)),-.12)
    cards(c,t,'5',PAP,'5f','5g',[(at('5f','there'),"No empty chair at the top"),(at('5f','Pollard'),'At the UN since 1989'),(at('5f','experienced'),'Seen as an experienced manager')],[(at('5g','powers'),"A caretaker's powers aren't clearly defined"),(at('5g','uncertain'),'Unclear how much she could do in a crisis')])
    numcard(c,t,'5',['The UN gets a','temporary leader'],PAP)
# ================= 4: neon =================
NEO=dict(r=18,card='140a33',ink='eafcff',f='punch',b='sans',yes='12b89a',no='e0317a',dim='05020f',st='5b3dff',tag='e0317a',z=50)
def neon_bg(c):
    lin(c,0,0,0,H,[(0,'0a0424',1),(.55,'3a0f63',1),(.63,'ff3d8b',1),(.632,'0a0424',1),(1,'12063a',1)]); c.paint()
    c.arc(960,640,300,3.1416,0); c.close_path(); lin(c,0,340,0,640,[(0,'ffd75e',1),(1,'ff3d8b',1)]); c.fill()
    for k in range(7): y=640-k*38-10; c.rectangle(640,y-12+k*1.3,640,max(3,15-k*2)); col(c,'3a0f63'); c.fill()
def glowline(c,h,w,a=1):
    p=c.copy_path()
    for m,al in ((6,.08),(3.2,.16),(1.8,.3)): c.new_path(); c.append_path(p); c.set_line_width(w*m); col(c,h,al*a); c.stroke()
    c.new_path(); c.append_path(p); c.set_line_width(w); col(c,h,a); c.stroke_preserve(); c.set_line_width(w*.35); c.set_source_rgba(1,1,1,.8*a); c.stroke()
def chipd(c,s,t,h='29f0c8',lab='AI'):
    for i in range(6):
        for sx,sy,vx,vy in ((-1,0,-1,0),(1,0,1,0),(0,-1,0,-1),(0,1,0,1)):
            o=(i-2.5)*40; x,y=(sx*130,o) if sx else (o,sy*130); c.move_to(x,y); c.line_to(x+vx*46,y+vy*46); glowline(c,h,5)
    rr(c,-130,-130,260,260,22); c.set_source_rgba(*hx('0a0424'),.95); c.fill_preserve(); glowline(c,h,7); rr(c,-84,-84,168,168,12); glowline(c,'ff3d8b',4); T(c,lab,0,42,120,'ffffff','punch','m')
def s4(c,t):
    blit(c,cached(neon_bg,C.FORMAT_RGB24)); q=(t*.6)%1
    for k in range(12): y=683+((k+q)/12)**2.2*400; c.move_to(0,y); c.line_to(W,y); c.set_line_width(2.5); col(c,'29f0c8',.15+.5*(y-683)/400); c.stroke()
    for k in range(-16,17): c.move_to(960+k*46,683); c.line_to(960+k*260,H); c.set_line_width(2.2); col(c,'29f0c8',.33); c.stroke()
    a=B['4b'][0]; b=B['4c'][0]; f=B['4f'][0]; w=B['4w'][0]
    if t<a+.3:
        for i in range(8):
            an=i*math.pi/4+.2; x0,y0=960+math.cos(an)*200,450+math.sin(an)*200; x1,y1=960+math.cos(an)*900,450+math.sin(an)*430; c.move_to(x0,y0); c.line_to((x0+x1)/2,y0); c.line_to((x0+x1)/2,y1); c.line_to(x1,y1); glowline(c,'5b7dff',3,.7)
            u=(t*.5+i*.13)%1; c.arc(x0+(x1-x0)*u if u<.5 else x0+(x1-x0)*u,y0 if u<.5 else y1,8,0,7); col(c,'ffffff',.9); c.fill()
        scaled(c,960,450,1.25*(1+.02*math.sin(t*4))*(1-on(t,a-.1,.4)),lambda:chipd(c,1,t))
    if a-.1<t<b:
        n=int(331*E5((t-at('4b','331')+.2)/1.2)) if t>at('4b','331')-.2 else 0; k=pop(t,a)*(1-on(t,b-.4,.35))
        def v(): box(c,-560,-190,1120,380,24,'0a0424',.94,'29f0c8',6); T(c,'US HOUSE VOTE',0,-110,56,'29f0c8','punch','m'); T(c,str(n),-230,100,210,'ffffff','punch','m'); T(c,'YES',-230,160,44,'29f0c8','punch','m'); T(c,'0',250,100,210,'ffffff','punch','m'); T(c,'NO',250,160,44,'ff3d8b','punch','m')
        scaled(c,960,400,k,v); k=pop(t,at('4b','Now it goes')-.1)*(1-on(t,b-.4,.35))
        scaled(c,960,760,k,lambda:(box(c,-520,-60,1040,120,20,'0a0424',.94,'ff3d8b',5),T(c,"Next: the President's desk. Sign or not?",0,18,50,'ffffff','sans','m',maxw=960)))
    if b-.1<t<f+.5:
        for i,(ph,l1,l2,h) in enumerate((('It would keep','Advanced chips','kept out of China','ff3d8b'),('add checks','Smuggling checks','track where chips go','29f0c8'),('press allies','Chip machines','allies asked to limit sales','ffd75e'))):
            k=pop(t,at('4c',ph)-.1); x=360+i*600
            def ic(i=i,l1=l1,l2=l2,h=h):
                box(c,-265,-280,530,560,24,'0a0424',.94,h,6); c.save(); c.translate(0,-80); c.scale(.72,.72)
                if i==0: chipd(c,1,t,h); c.move_to(-190,190); c.line_to(190,-190); glowline(c,'ffffff',16)
                if i==1: c.arc(0,-40,100,2.6,.54); c.line_to(0,170); c.close_path(); glowline(c,h,10); c.arc(0,-40,40,0,7); glowline(c,'ffffff',7); r=(t*.8)%1; c.save(); c.translate(0,170); c.scale(1,.35); c.arc(0,0,60+140*r,0,7); c.restore(); col(c,h,1-r); c.set_line_width(6); c.stroke()
                if i==2: rr(c,-170,-90,340,240,18); glowline(c,h,9); rr(c,-110,-160,120,70,8); glowline(c,h,7); c.move_to(-50,-20); c.line_to(-50+100*math.sin(t*2),90); glowline(c,'ffffff',7); c.move_to(-130,100); c.line_to(130,100); glowline(c,'29f0c8',7); c.arc(100,-30,26,0,7); glowline(c,'ff3d8b',7)
                c.restore(); T(c,l1,0,130,54,'ffffff','punch','m',maxw=480); T(c,l2,0,195,34,'cfe9ff','sans','m',maxw=480)
            scaled(c,x,500,k,ic)
    if t>w-.6:
        fl=.5+.5*math.sin(t*9)*math.sin(t*3.7); x1=430; x2=1490
        for x,l,h in ((x1,'US','29f0c8'),(x2,'CHINA','ff3d8b')):
            c.arc(x,590,150,0,7); c.set_source_rgba(*hx('0a0424'),.95); c.fill_preserve(); glowline(c,h,8); T(c,l,x,620,86 if l=='US' else 70,'ffffff','punch','m')
        c.move_to(x1+160,590); 
        for i in range(1,24): c.line_to(x1+160+(x2-x1-320)*i/24,590+(26*fl if i in(11,12,13) else 6)*math.sin(i*2.3+t*8))
        c.line_to(x2-160,590); glowline(c,'ffd75e',6,.45+.5*fl); box(c,820,488,280,72,14,'0a0424',.9,'ffd75e',4,sh=0); T(c,'trade truce',960,538,46,'ffd75e','sans','m')
        k=pop(t,at('4w','ASML')-.3); scaled(c,960,790,k,lambda:(box(c,-430,-80,860,160,22,'0a0424',.95,'ffd75e',6),T(c,'ASML, Netherlands',0,-8,58,'ffffff','punch','m'),T(c,'leading maker of chip-making machines',0,48,36,'ffd75e','sans','m',maxw=800)))
        chips(c,t,[(at('4w','complicate'),'US-China truce at risk',''),(at('4w','hit big'),'Suppliers under pressure','')],340,NEO)
    cards(c,t,'4',NEO,'4f','4g',[(at('4f','protects'),'Protects national security'),(at('4f','harder'),'Makes powerful chips harder to smuggle')],[(at('4g','China promises'),'China promises countermeasures'),(at('4g','The European'),'EU objects to US rules beyond US borders'),(at('4g','And Nvidia'),'Nvidia: wide use of US chips helps America lead')])
    numcard(c,t,'4',['US Congress targets','AI chips for China'],NEO)
# ================= 3: pencil sketch =================
SKE=dict(r=8,card='fffdf6',ink='2a2f3a',f='hand',b='hand',yes='3f7a57',no='b0483c',dim='d8d2c0',st='2a2f3a',tag='3a4a63',z=74)
def sk_bg(c):
    c.set_source_rgb(*hx('f4eee0')); c.paint(); r=np.random.default_rng(8)
    for _ in range(7000): x,y=r.uniform(0,W),r.uniform(0,H); c.move_to(x,y); c.line_to(x+r.uniform(2,9),y+r.uniform(-1,1)); c.set_line_width(1); c.set_source_rgba(.4,.35,.25,.10); c.stroke()
def pen(c,pts,t,s,d,h='2a2f3a',w=5,fill=None,seed=0):
    """hand-drawn line that draws itself from time s in d seconds, with a gentle boil"""
    p=np.array(pts,float); u=ez((t-s)/d)
    if u<=0: return
    L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; n=max(3,int(L[-1]/16)); q=np.linspace(0,L[-1]*u,max(2,int(n*u)+1)); X=np.interp(q,L,p[:,0]); Y=np.interp(q,L,p[:,1])
    if fill and u>=1: c.move_to(*p[0]); [c.line_to(*z) for z in p[1:]]; c.close_path(); col(c,fill,ez((t-s-d)/.4)); c.fill()
    for k in (0,1):
        r=np.random.default_rng(seed*7+k+int(t*5)%3); jx,jy=r.normal(0,1.3,len(X)),r.normal(0,1.3,len(X)); c.move_to(X[0],Y[0]); [c.line_to(x+a,y+b) for x,y,a,b in zip(X[1:],Y[1:],jx[1:],jy[1:])]; c.set_line_width(w*(.8 if k else 1)); col(c,h,.55 if k else .9); c.stroke()
def elli(x,y,a,b,n=40,s=0): return [(x+a*math.cos(s+i/n*6.4),y+b*math.sin(s+i/n*6.4)) for i in range(n+1)]
def chair3(c,x,t,s,m,h):
    f=lambda L:[(x+m*a,b) for a,b in L]
    pen(c,f([(-120,760),(-150,440),(-130,400),(-60,400),(-40,440),(-30,620)]),t,s,.8,fill=h,seed=1); pen(c,f([(-30,620),(130,620),(140,700),(-100,700)]),t,s+.4,.6,fill=h,seed=2); pen(c,f([(-20,560),(120,555),(135,585),(125,620)]),t,s+.6,.5,seed=3); pen(c,f([(-100,700),(-105,790)]),t,s+.8,.2); pen(c,f([(130,700),(135,790)]),t,s+.8,.2)
def flag(c,x,y,k,t,s):
    pen(c,[(x,y+430),(x,y)],t,s,.5,w=7); w=230; h=140; wv=lambda u:7*math.sin(u*5+t*2.4)
    e=ez((t-s-.5)/.6)
    if e<=0: return
    c.save(); c.push_group()
    def strip(v0,v1,hh,u0=0,u1=1):
        n=16; c.move_to(x+w*u0,y+h*v0+wv(u0)); [c.line_to(x+w*(u0+(u1-u0)*i/n),y+h*v0+wv(u0+(u1-u0)*i/n)) for i in range(n+1)]; [c.line_to(x+w*(u0+(u1-u0)*i/n),y+h*v1+wv(u0+(u1-u0)*i/n)) for i in range(n,-1,-1)]; c.close_path(); col(c,hh); c.fill()
    strip(0,1,'ffffff')
    if k=='us':
        for i in range(0,13,2): strip(i/13,(i+1)/13,'c0483f')
        strip(0,7/13,'3d4f80',0,.42)
        for a in range(5):
            for b in range(4): c.arc(x+w*(.045+a*.08),y+h*(.08+b*.125)+wv(.045+a*.08),3.4,0,7); col(c,'ffffff'); c.fill()
    else:
        strip(.1,.25,'3f66ad'); strip(.75,.9,'3f66ad')
        for r in (0,math.pi): pts=[(x+w/2+30*math.sin(r+i*2.094),y+h/2+wv(.5)-30*math.cos(r+i*2.094)) for i in range(3)]; c.move_to(*pts[0]); c.line_to(*pts[1]); c.line_to(*pts[2]); c.close_path(); c.set_line_width(6); col(c,'3f66ad'); c.stroke()
    c.pop_group_to_source(); c.paint_with_alpha(e); c.restore(); pen(c,[(x+w*i/16,y+wv(i/16)) for i in range(17)]+[(x+w*i/16,y+h+wv(i/16)) for i in range(16,-1,-1)]+[(x,y)],t,s+.3,.7,w=4)
def s3(c,t):
    blit(c,cached(sk_bg,C.FORMAT_RGB24)); a=B['3a'][0]; w=B['3w'][0]
    if t<w-.5:
        s=a+2.2; pen(c,[(60,800),(1860,800)],t,s,.8,w=6); 
        pass
        flag(c,170,200,'us',t,s+.2); flag(c,1560,200,'il',t,s+.4); chair3(c,560,t,s+.3,1,'c9d3df'); chair3(c,1360,t,s+.5,-1,'dcd3c2')
        pen(c,elli(960,650,170,34),t,s+.9,.7,fill='e9dfc8'); pen(c,[(960,684),(960,790)],t,s+1.2,.2,w=8); pen(c,[(890,795),(1030,795)],t,s+1.3,.2)
        k=on(t,s+1.4); T(c,'Donald Trump',560,880,66,'2a2f3a','hand','m',k); T(c,'Gadi Eisenkot',1360,880,66,'2a2f3a','hand','m',k)
        k=on(t,at('3b','December'))*(1-on(t,B['3c'][0]-.4,.3)); T(c,'in office since December 10',1360,930,48,'b0483c','hand','m',k)
        for i,(ph,l1,l2,x) in enumerate((('the war with','The war','with Iran',820),('and Trump',"Gaza peace plan",'20 points',1100))):
            k=pop(t,at('3b',ph)-.1)*(1-on(t,B['3c'][0]-.4,.3)); scaled(c,x,400,k,lambda:(box(c,-130,-150,260,300,4,'fffdf6',1,'2a2f3a',4),[ (c.move_to(-90,30+j*28),c.line_to(90 if j<3 else 20,30+j*28),c.set_line_width(3),col(c,'8b8674'),c.stroke()) for j in range(4)],T(c,l1,0,-70,54,'2a2f3a','hand','m',maxw=235),T(c,l2,0,-15,50,'b0483c','hand','m')),(-.05,.06)[i])
        k=pop(t,at('3c',"Eisenkot's message")-.2)*(1-on(t,B['3f'][0]-.4,.3))
        def q(): box(c,-560,-150,1120,300,8,'fffdf6',1,'2a2f3a',5); T(c,"Not regime change from the air.",0,-60,78,'2a2f3a','hand','m'); T(c,"Focus: stop a nuclear weapon.",0,30,78,'b0483c','hand','m',on(t,at('3c','so focus')-.2)); T(c,'as described to CBS News by an Israeli official',0,104,46,'6b6756','hand','m')
        scaled(c,960,340,k,q)
    else:
        s=w-.4; P=[(430,'Iran',at('3w','Iran')),(790,'Gaza',at('3w','Gaza')),(1130,'Syria',at('3w','Syria')),(1490,'Lebanon',at('3w','Lebanon'))]; pen(c,elli(960,360,330,90),t,s,.8,fill='e4e9ef'); T(c,"The Trump-Eisenkot talks",960,382,70,'2a2f3a','hand','m',on(t,s+.6),maxw=580)
        for x,l,q in P: pen(c,[(960+(x-960)*.35,445),(x,560)],t,q-.3,.4); pen(c,elli(x,640,150,78),t,q-.1,.5,fill='fffdf6'); T(c,l,x,665,80,'2a2f3a','hand','m',on(t,q+.1))
        k=pop(t,at('3w','the result')-.1); scaled(c,960,835,k,lambda:(rr(c,-500,-62,1000,120,12),col(c,'f4eee0'),c.fill_preserve(),c.set_line_width(8),col(c,'b0483c'),c.stroke(),T(c,'Meeting result not public when this was made',0,20,60,'b0483c','hand','m',maxw=940)),-.02)
        k=pop(t,w-.1); scaled(c,960,200,k,lambda:(box(c,-230,-42,460,84,42,'3a4a63',sh=.2),T(c,'WORLD IMPACT',0,18,46,'ffffff','black','m',maxw=400)))
    cards(c,t,'3',SKE,'3f','3g',[(at('3f','a narrower'),'A narrower goal in the war'),(at('3f','an Israeli'),'A government committed to the Gaza peace plan')],[(at('3g','Netanyahu'),"Netanyahu: the goal should be bringing down Iran's regime"),(at('3g','And at home'),'10+ days of protests at home, some violent')])
    numcard(c,t,'3',["Trump meets Israel's",'new prime minister'],SKE)
# ================= 2: painted =================
PNT=dict(r=16,card='1c1b3f',ink='fff3df',f='title',b='sans',yes='d98a35',no='4f6fc0',dim='0b0a24',tag='d9602f',z=50)
P2={}
def p2init():
    sk=sky([(0,'1a1745'),(.3,'3d2d73'),(.48,'a5548c'),(.6,'f09077'),(.66,'ffc98f'),(1,'ffc98f')]); cl=over(cloud(1500,640,1300,300,41),cloud(300,650,1100,200,43)); st=cv2.convertScaleAbs(stars(200,5,.4,milky=False),alpha=.7)
    def sea(c,a='6a4a86',b='171740',g='ffc08a'):
        c.rectangle(-PX,690,LW,H); lin(c,0,690,0,H,[(0,a,1),(1,b,1)]); c.fill(); r=np.random.default_rng(6)
        for _ in range(420): y=694+r.random()**1.7*420; l=(8+(y-690)*.22)*r.uniform(.5,1.6); x=r.uniform(-PX,W+PX); c.move_to(x,y); c.line_to(x+l,y); c.set_line_width(1.5+(y-690)*.008); col(c,g,r.uniform(.08,.4)); c.stroke()
    def br(c):
        for x in range(-240,2200,150):
            if not 760<x<1160: c.rectangle(x-14,560,28,250); lin(c,x-14,0,x+14,0,[(0,'4a3c66',1),(1,'221d40',1)]); c.fill(); c.rectangle(x-26,546,52,18); col(c,'3a3058'); c.fill()
        c.rectangle(-PX,520,LW,28); col(c,'2c2550'); c.fill(); c.rectangle(-PX,516,LW,6); col(c,'f0a58f'); c.fill()
        for q in (0,34):
            c.move_to(740,520); c.curve_to(840,300+q,1080,300+q,1180,520); c.set_line_width(16 if q==0 else 8); col(c,'3a3058'); c.stroke()
        for k in range(1,10): u=k/10; x=740*(1-u)**3+3*840*u*(1-u)**2+3*1080*u*u*(1-u)+1180*u**3; y=520*(1-u)**3+3*300*u*(1-u)**2+3*300*u*u*(1-u)+520*u**3; c.move_to(x,y); c.line_to(x,520); c.set_line_width(5); col(c,'3a3058'); c.stroke()
        # road deck in front, main span missing
        for x0,x1 in ((-PX,700),(1230,W+PX)): poly(c,[(x0,612),(x1+(10 if x0<0 else 0),612),(x1,640),(x0,640)],'1d1838'); c.rectangle(x0,606,x1-x0,6); col(c,'c9789a'); c.fill()
        for x in range(-200,2200,190):
            if not 690<x<1240: c.rectangle(x-18,640,36,220); lin(c,x-18,0,x+18,0,[(0,'2c2550',1),(1,'14112c',1)]); c.fill()
        poly(c,[(700,612),(770,700),(752,712),(690,640)],'1d1838'); poly(c,[(1230,612),(1170,690),(1186,702),(1240,640)],'1d1838')
    def l(f): s,c=new(); f(c); return arr(s)
    P2.update(sk=sk,cl=cl,st=st,sea=l(sea),br=l(br)); n=sky([(0,'070b26'),(.4,'14205a'),(.62,'4a4f8f'),(.68,'5f63a0'),(1,'5f63a0')]); P2.update(sk2=n,st2=stars(420,9,.6),sea2=l(lambda c:sea(c,'3a3f7a','0a0c26','cfe0ff')),cl2=cloud(1300,660,1700,190,47,tones=('27306a','43508f','7f86bd','d8d4ee')))
def train(c,x,y,n,h,lit='ffd98f'):
    for i in range(n):
        X=x+i*132; rr(c,X,y-58,126,52,10); col(c,h); c.fill(); c.rectangle(X,y-22,126,6); col(c,'ffffff',.5); c.fill()
        for k in range(5): c.rectangle(X+10+k*23,y-48,15,18); col(c,lit); c.fill()
def s2np(t):
    if not P2: p2init()
    a=B['2a'][0]; w=B['2w'][0]; fr=np.zeros((H,W,3),np.uint8); night=ez((t-w+.7)/.8)
    if night<1:
        cm=Cam(1.02+.10*ez((t-a)/22),dx=30*math.sin((t-a)*.09),fy=560,fx=960); cm.put(fr,P2['sk'],.05); cm.put(fr,P2['st'],.05); cm.put(fr,P2['cl'],.2,ox=-(t-a)*3); cm.put(fr,P2['sea'],.5); cm.put(fr,P2['br'],1)
        for k in range(16): u=((t*.11+k/16)%1); x,y=cm.pt(1010+70*u*2+18*math.sin(k*3+t*.6),520-330*u); r=int(26+110*u); o=fr[max(0,int(y)-r):int(y)+r,max(0,int(x)-r):int(x)+r]; g=np.hypot(*np.mgrid[-r:r,-r:r])/r; m=(np.clip(1-g,0,1)**1.4*.30*math.sin(math.pi*u))[:o.shape[0],:o.shape[1],None]; o[:]=(o*(1-m)+np.array([70,48,58])*m).astype(np.uint8)
    if night>0:
        f2=np.zeros_like(fr); cm=Cam(1.0+.04*ez((t-w)/12),fy=600); cm.put(f2,P2['sk2'],.05); cm.put(f2,P2['st2'],.05); cm.put(f2,P2['cl2'],.2,ox=(t-w)*5); cm.put(f2,P2['sea2'],.5); d=silhouette(P2['br'],'141636'); cm.put(f2,d,1); r=np.random.default_rng(3)
        for _ in range(230): x,y,v=r.random(3); cv2.circle(f2,(int((x*W+30*math.sin(t*.7+v*9)+t*12*v)%W),int(((y+t*(.03+.05*v))%1)*H)),int(1+2.6*v),(255,245,235),-1,cv2.LINE_AA)
        fr=f2 if night>=1 else cv2.addWeighted(fr,1-night,f2,night,0)
    return grade(fr,.15)
def s2(c,t):
    a=B['2a'][0]; w=B['2w'][0]; f=B['2f'][0]
    if t<w-.4:
        k=on(t,at('2b','links')); k2=on(t,at('2b','to Crimea'))
        for x,l,l2,q,h in ((300,'CRIMEA','annexed by Russia in 2014',k2,'fff3df'),(1620,'RUSSIA','',k,'fff3df')): box(c,x-215,770,430,112 if l2 else 84,14,'1c1b3f',.88*q,sh=0); T(c,l,x,826,52,h,'title','m',q); T(c,l2,x,864,29,'ffc98f','sans','m',q)
        for ph,l,x in (('Friday','Friday, Dec 18',700),('Sunday','Sunday, Dec 20',1220)): k=pop(t,at('2b',ph)-.1)*(1-on(t,B['2c'][0]-.3,.3)); scaled(c,x,270,k,lambda:(box(c,-220,-50,440,100,16,'d9602f'),T(c,l,0,16,46,'ffffff','sans','m')))
        k=pop(t,B['2c'][0])*(1-on(t,f-.3,.3))
        scaled(c,640,270,k,lambda:(box(c,-310,-70,620,140,16,'1c1b3f',.94,'6fd08a',5),T(c,'Local trains',0,-6,50,'ffffff','sans','m'),T(c,'running again',0,46,38,'6fd08a','sans','m')))
        scaled(c,1300,270,pop(t,at('2c','but long')-.05)*(1-on(t,f-.3,.3)),lambda:(box(c,-310,-70,620,140,16,'1c1b3f',.94,'ff6b57',5),T(c,'Long-distance trains',0,-6,50,'ffffff','sans','m'),T(c,'still stopped',0,46,38,'ff6b57','sans','m')))
        if t>B['2c'][0]-.5: train(c,-560+(t-B['2c'][0]+.5)*115,520,4,'8f4a52'); 
    else: chips(c,t,[(at('2w','December'),'Dec 24 to 26','planned pause in attacks'),(at('2w','If that'),'If it holds','a small step toward trust'),(at('2w','If it breaks'),'If it breaks','peace gets even harder')],360,PNT)
    cards(c,t,'2',PNT,'2f','2g',[(at('2f','this is'),'Key supply route for Russian forces'),(at('2f','severely'),"Think tank ISW: strike campaign has \"severely degraded\" Russian supply lines")],[(at('2g','goods'),'Russian-installed officials: goods moving by other routes'),(at('2g','And analysts'),'Analysts: single strikes may have limited immediate effect')])
    numcard(c,t,'2',['Ukraine hits the','Crimean Bridge again'],PNT)
# ================= 1: map =================
MAP=dict(r=16,card='fffaf0',ink='2b2620',f='black',b='sans',yes='d9601a',no='2f4a6b',dim='3a2f22',tag='d9601a',z=50)
LON0,LON1,LAT0,LAT1=30,68,18,42; MS=100  # px per degree longitude on the big map
KY=1/math.cos(math.radians(30)); mp=lambda lo,la:((lo-LON0)*MS,(LAT1-la)*MS*KY)
_map=None
def bigmap():
    global _map
    if _map is not None: return _map
    w,h=int((LON1-LON0)*MS),int((LAT1-LAT0)*MS*KY); s=C.ImageSurface(C.FORMAT_RGB24,w,h); c=C.Context(s); c.set_source_rgb(*hx('b9d0d2')); c.paint(); g=gpd.read_file('ne/50m_cultural/ne_50m_admin_0_countries.shp').cx[LON0:LON1,LAT0:LAT1]
    pol=[(r.NAME,p) for _,r in g.iterrows() for p in (r.geometry.geoms if r.geometry.geom_type=='MultiPolygon' else [r.geometry])]
    def path(p):
        for ring in [p.exterior,*p.interiors]: q=[mp(*z[:2]) for z in ring.coords]; c.move_to(*q[0]); [c.line_to(*z) for z in q[1:]]; c.close_path()
    for k in (26,18,10): 
        for _,p in pol: path(p)
        c.set_line_width(k*2); c.set_line_join(C.LINE_JOIN_ROUND); c.set_source_rgba(1,1,1,.13); c.stroke()
    HL={'Iraq':'f3d9a4','Iran':'e9c48a','Kuwait':'f0b877'}
    for n,p in pol: path(p); col(c,HL.get(n,'eadfc8')); c.fill()
    s.flush(); a=np.frombuffer(s.get_data(),np.uint8).reshape(h,w,4)[...,:3].copy(); r=np.random.default_rng(2); land=(np.abs(a.astype(int)-np.array(bgr('b9d0d2'))).sum(2)>40).astype(np.float32)
    ht=sum(cv2.resize(r.random((max(3,h//z),max(3,w//z))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)*z for z in (300,140,60,26))/300; gx=cv2.Sobel(ht,cv2.CV_32F,1,0,ksize=5)+cv2.Sobel(ht,cv2.CV_32F,0,1,ksize=5); gx/=gx.std(); m=(1+.045*np.clip(gx,-2.5,2.5)*land)[...,None]; a=np.clip(a*m,0,255).astype(np.uint8)
    A=np.dstack([a,np.full((h,w),255,np.uint8)]).copy(); s=C.ImageSurface.create_for_data(A,C.FORMAT_RGB24,w,h); c=C.Context(s)
    for _,p in pol: path(p)
    c.set_line_width(4); col(c,'8d7656',.85); c.stroke(); s.flush(); _map=A[...,:3].copy(); return _map
CM=[]
def mcam(t):
    a=B['1a'][0]; w=B['1w'][0]; K_=[(a-1,49,31.5,.62),(a+2.5,49,31.5,.66),(B['1b'][0]+1.5,46.1,31.9,1.55),(B['1c'][0]+6,46.2,31.6,1.7),(B['1d'][0]-.3,46.3,31.5,1.7),(B['1d'][0]+1.6,48.0,29.9,1.75),(B['1f'][0]+16,48.2,29.9,1.85),(w-.5,48.2,29.9,1.85),(w+1.6,51.0,28.6,.92),(w+16,51.6,28.4,.99)]
    for p,q in zip(K_,K_[1:]):
        if t<=q[0]: k=ez((t-p[0])/(q[0]-p[0])); return [u+(v-u)*k for u,v in zip(p[1:],q[1:])]
    return K_[-1][1:]
def s1np(t):
    m=bigmap(); lo,la,z=mcam(t); x,y=mp(lo,la); return cv2.warpAffine(m,np.float32([[z,0,960-x*z],[0,z,520-y*z]]),(W,H),flags=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def s1(c,t):
    lo,la,z=mcam(t); cx,cy=mp(lo,la); P=lambda a,b:((mp(a,b)[0]-cx)*z+960,(mp(a,b)[1]-cy)*z+520); a=B['1a'][0]; w=B['1w'][0]
    for n,o,l,s in (('IRAQ',43.0,33.2,40),('IRAN',53.5,32.8,54),('KUWAIT',47.35,29.05,24),('SAUDI ARABIA',45.0,25.5,40)):
        x,y=P(o,l); T(c,' '.join(n) if len(n)<7 else n,x,y,max(18,s*(z**.6)),'5a4630','black','m',.8)
    for n,o,l in (('Baghdad',44.4,33.3),('Basra',47.8,30.5),('Tehran',51.4,35.7)):
        x,y=P(o,l); c.arc(x,y,7,0,7); col(c,'2b2620'); c.fill(); T(c,n,x+14,y-10,30,'2b2620','sans')
    s=B['1b'][0]; k=on(t,s-.2,1.6); pts=[(44.4,33.3),(44.8,32.4),(45.3,31.6),(46.2,31.0),(47.0,30.7),(47.8,30.5)]
    if k>0:
        q=[P(*p) for p in pts]; d=np.r_[0,np.cumsum([math.dist(u,v) for u,v in zip(q,q[1:])])]; c.move_to(*q[0]); L=d[-1]*k
        for i in range(1,len(q)):
            if d[i]<=L: c.line_to(*q[i])
            else: u=(L-d[i-1])/(d[i]-d[i-1]); c.line_to(q[i-1][0]+(q[i][0]-q[i-1][0])*u,q[i-1][1]+(q[i][1]-q[i-1][1])*u); break
        c.set_line_width(9); col(c,'d9601a'); c.stroke()
    def ping(o,l,h,s0,lab,sub,dx,dy):
        k=pop(t,s0)
        if k<=0: return
        x,y=P(o,l); 
        for j in (0,.5): r=(t*.7+j)%1; c.arc(x,y,16+80*r,0,7); c.set_line_width(5); col(c,h,(1-r)*.8); c.stroke()
        c.arc(x,y,15*k,0,7); col(c,h); c.fill_preserve(); c.set_line_width(4); col(c,'ffffff'); c.stroke()
        if lab: ww=max(tw(c,lab,'black',38),tw(c,sub,'sans',30))+56; scaled(c,x+dx,y+dy,k*(1-on(t,(B['1f'][0]-.4),.3)),lambda:(box(c,-ww/2,-62,ww,124,14,h),T(c,lab,0,-8,38,'ffffff','black','m'),T(c,sub,0,38,30,'ffffff','sans','m')))
    ping(46.2,31.0,'c62f1d',at('1a','deadly')if t<B['1b'][0] else B['1b'][0]-5,'Drone strike, Monday' if t<B['1d'][0]-.2 else '','Dhi Qar province, 4 killed',-20,-150) if t<w-.4 else None
    if t>B['1d'][0]: ping(47.52,29.35,'2f4a6b',at('1d','missiles') ,'' if t>w-.6 else 'Air base in Kuwait','Iran says it fired missiles; damage unconfirmed',330,130)
    for i,(id,ph,l1,l2,e) in enumerate((('1b','commander','Killed, per Iraqi officials:','1 militia commander + 3 Iranian advisers','1c'),('1c','declined','US military: no comment','US official to Axios: US did strike in Iraq','1d'),('1d','No US','No US casualties reported','',"1f"))):
        k=pop(t,at(id,ph)-.2)*(1-on(t,B[e][0]-.35,.3)); scaled(c,1360,300,k,lambda:(box(c,-440,-88,880,176,16,'fffaf0',1,'d9601a',5),T(c,l1,0,-14 if l2 else 18,44,'2b2620','black','m',maxw=820),T(c,l2,0,48,36,'5a4630','sans','m',maxw=820)))
    if t>w-.5:
        q=at('1w','Tankers'); k=on(t,q-.4,.6); route=[(48.9,29.3),(50.3,28.0),(52.0,26.6),(54.2,25.75),(55.4,26.15),(56.1,26.55),(56.65,26.55),(56.95,25.9),(57.5,25.2),(58.8,24.7),(61,24.2)]; r=[P(*p) for p in route]
        if k>0:
            c.move_to(*r[0]); [c.line_to(*p) for p in r[1:]]; c.set_dash([18,14],-t*30); c.set_line_width(6); col(c,'2f4a6b',k); c.stroke(); c.set_dash([]); d=np.r_[0,np.cumsum([math.dist(u,v) for u,v in zip(r,r[1:])])]
            for j in range(4): u=((t*.045+j/4)%1)*d[-1]; x=np.interp(u,d,[p[0] for p in r]); y=np.interp(u,d,[p[1] for p in r]); poly(c,[(x-26,y),(x+26,y),(x+17,y+13),(x-19,y+13)],'b3261a',k); c.rectangle(x-19,y-15,13,15); col(c,'fffaf0',k); c.fill(); c.rectangle(x-2,y-7,20,7); col(c,'2b2620',k); c.fill()
            x,y=P(56.45,26.45); T(c,'Strait of Hormuz',x+18,y-24,34,'2f4a6b','black',a=k)
        chips(c,t,[(at('1w','February'),'Feb 28','the war began'),(at('1w','it spreads'),'The fear','it spreads further'),(at('1w','Tankers'),'Shipping','tankers hit near Iraq'),(at('1w','push up'),'Fuel prices','could rise worldwide')],310,MAP)
    cards(c,t,'1',MAP,'1f','1g',[(at('1f','they target'),'Targets militia commanders'),(at('1f','Iraqi'),'Iraqi militias attacked US bases earlier in this war')],[(at('1g','Iraq calls'),'Iraq: a "criminal attack" on its sovereignty'),(at('1g','Iran says'),'Iran vows to use "all its capabilities" to defend its people')])
    numcard(c,t,'1',['Iran blames the US','for a strike in Iraq'],MAP)
# ================= intro / outro =================
TI=None
def tiles():
    global TI
    if TI is None: TI={k:cv2.imread(f'tile{k}.jpg') for k in '54321'}
    return TI
def io_np(t,intro):
    fr=np.zeros((H,W,3),np.uint8); g=np.linspace(0,1,H)[:,None,None]; fr[:]=(np.array([54,22,18])*(1-g)+np.array([24,10,8])*g).astype(np.uint8); s0=0 if intro else B['o1'][0]-.4; TT=tiles()
    X=[(110,230),(690,230),(1270,230),(400,590),(980,590)]
    for i,k in enumerate('54321'):
        q=E5((t-s0-.1-i*.12)/.7); 
        if q<=0: continue
        w,h=540,304; z=1.10+.05*math.sin(t*.5+i); im=TT[k]; ih,iw=im.shape[:2]; cw,ch=int(iw/z),int(ih/z); ox=int((iw-cw)*(.5+.5*math.sin(t*.35+i))); im=cv2.resize(im[(ih-ch)//2:(ih-ch)//2+ch,ox:ox+cw],(w,h),interpolation=cv2.INTER_AREA); x,y=X[i]; y+=int((1-q)*600)
        if y<H: v=min(h,H-y); fr[y:y+v,x:x+w]=im[:v]
    return fr
def io(c,t,intro):
    X=[(110,230),(690,230),(1270,230),(400,590),(980,590)]; s0=0 if intro else B['o1'][0]-.4; hot={'2':('2w',),'4':()} 
    for i,k in enumerate('54321'):
        q=E5((t-s0-.1-i*.12)/.7); x,y=X[i]; y+=(1-q)*600; hl=(not intro) and ((k=='2' and at('o1','Christmas')<t<at('o1','and a')) or (k=='4' and at('o1','decision')<t<B['o2'][0])); rr(c,x,y,540,304,4); c.set_line_width(12 if hl else 5); col(c,'ffc35a' if hl else 'ffffff'); c.stroke(); box(c,x,y+234,540,70,0.1,'10121a',.86,sh=0); box(c,x+12,y+246,54,46,6,ACC[k],sh=0); T(c,k,x+39,y+282,38,'ffffff','black','m'); T(c,NAMES[k],x+82,y+283,36,'ffffff','black',maxw=440)
    if intro:
        k=pop(t,B['i3'][0]-.2+ (B['i3'][1]-B['i3'][0])*.75); scaled(c,960,560,k,lambda:(box(c,-560,-170,1120,340,18,'d4142a'),T(c,'G9 NEWS',0,40,220,'ffffff','black','m',maxw=1040),T(c,'5 stories. Both sides. What it means.',0,120,48,'ffffff','sans','m')))
    else:
        k=pop(t,B['o2'][0]+.1); scaled(c,960,560,k,lambda:(box(c,-600,-190,1200,380,18,'d4142a'),T(c,'Which story matters most to you?',0,-70,66,'ffffff','black','m',maxw=1100),T(c,'Tell us in the comments',0,10,52,'ffffff','sans','m'),T(c,'Voice and pictures made with AI tools. Sources in the description.',0,120,34,'ffffff','sans','m',.95)))
SFR=C.ImageSurface(C.FORMAT_RGB24,W,H)
def scene(t,s,ov=True):
    np_=None
    if s=='2': np_=s2np(t)
    elif s=='1': np_=s1np(t)
    elif s in 'io': np_=io_np(t,s=='i')
    c=C.Context(SFR)
    if np_ is not None:
        A=np.frombuffer(SFR.get_data(),np.uint8).reshape(H,W,4); SFR.flush(); A[...,:3]=np_; SFR.mark_dirty()
    {'5':s5,'4':s4,'3':s3,'2':s2,'1':s1}.get(s,lambda c,t:io(c,t,s=='i'))(c,t)
    if ov: overlay(c,t,s); logo2(c)
    SFR.flush(); return np.frombuffer(SFR.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
def frame(t):
    s=seg(t); fr=scene(t,s)
    n=[story_start(x) for x in '54321o']; 
    for a in n:
        if a-.45<=t<a-.10: k=ez((t-a+.45)/.35); p=scene(a-.46,seg(a-.46)); x=int(W*k); o=fr.copy(); o[:,:W-x]=p[:,x:]; o[:,W-x:]=fr[:,:x]; o[:,max(0,W-x-8):W-x+8]=(42,20,212); fr=o
    f=min(1,ez((END-t)/.8)); return fr if f>=1 else cv2.convertScaleAbs(fr,alpha=f)
if __name__=='__main__':
    if sys.argv[1]=='tiles':
        for k,t in (('5',at('5b','eleven')+2.6),('4',at('4a','selling')+1),('3',B['3b'][0]-.6),('2',B['2b'][0]+1),('1',B['1b'][0]+3.5)): f=scene(t,k,False); cv2.imwrite(f'tile{k}.jpg',f[150:940],[1,93])
    else: main(frame,0,END)
