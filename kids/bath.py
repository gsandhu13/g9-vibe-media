import sys,subprocess
from kidlib import *
import kidlib as K
BO,DO=(28.55,29.7),(66.1,67.3)   # jumps in
OUTB,OUTD=(88.3,89.3),(88.9,89.9)
foam=lambda t:ez((t-14)/7)*(1-ez((t-86.6)/3.2))
CAM=[(0,960,540,1),(20,960,540,1),(21.6,980,520,1.22),(28,980,520,1.22),(28.6,960,540,1),(30,960,540,1),(31,960,500,1.2),(43,960,500,1.2),(44.5,960,540,1),(49.5,960,540,1),(50.6,900,470,1.42),(58,960,500,1.35),(59,880,330,1.4),(65.4,880,330,1.4),(66.3,960,540,1),(67.4,960,540,1),(68.6,960,500,1.18),(80.5,960,500,1.18),(82,960,540,1),(98,960,540,1),(99.6,960,560,1.16),(112,960,560,1.16)]
def cam(t):
    for (a,*p),(b,*q) in zip(CAM,CAM[1:]):
        if a<=t<=b: k=ez((t-a)/(b-a)); return [u+(v-u)*k for u,v in zip(p,q)]
    return CAM[-1][1:]
def bub(c,x,y,r,tint=None,a=1):
    c.new_sub_path(); c.arc(x,y,r,0,2*pi); g=C.RadialGradient(x-r*.3,y-r*.35,r*.1,x,y,r); m=hx(tint) if tint else (.75,.93,1)
    g.add_color_stop_rgba(0,1,1,1,.25*a); g.add_color_stop_rgba(.75,*m,.35*a); g.add_color_stop_rgba(1,*m,.85*a); c.set_source(g); c.fill()
    c.new_sub_path(); c.arc(x,y,r,0,2*pi); c.set_line_width(max(2,r*.06)); c.set_source_rgba(1,1,1,.9*a); c.stroke()
    ell(c,x-r*.38,y-r*.42,r*.2,r*.12,'ffffff',-.7)
def sponge(c,x,y,rot=0):
    c.save(); c.translate(x,y); c.rotate(rot); box(c,-48,-30,96,60,18,'ffd84a'); 
    for dx,dy in ((-26,-10),(4,8),(24,-12),(-8,-16)): circ(c,dx,dy,6,'f0b429')
    for k in range(5): circ(c,-40+k*20,30,13,'ffffff')
    c.restore()
def room(c,t,ng):
    c.set_source_rgb(*mix('c9f1f7','8fa9d8',ng*.7)); c.paint(); c.set_line_width(5); c.set_source_rgba(1,1,1,.55)
    for x in range(-400,2400,120): c.move_to(x,-300); c.line_to(x,770)
    for y in range(-310,800,120): c.move_to(-400,y); c.line_to(2400,y)
    c.stroke(); col(c,mh('ffb8cf','c58fc0',ng*.6)); c.rectangle(-400,350,2900,26); c.fill()
    col(c,mh('f6d9a8','b59ab5',ng*.6)); c.rectangle(-400,770,2900,900); c.fill(); col(c,mh('ffffff','d5d8f0',ng)); c.rectangle(-400,758,2900,18); c.fill()
    # window
    box(c,190,110,330,330,40,'ffffff'); rr(c,212,132,286,286,26); c.save(); c.clip(); c.set_source_rgb(*mix('7fd3ff','2b3a86',ng)); c.paint()
    if ng<.6: cloud(c,300+30*math.sin(t*.2),230,.8,1-ng); cloud(c,430+20*math.sin(t*.25+1),330,.6,1-ng)
    if ng>.3:
        for k in range(12): circ(c,225+(k*83)%262,150+(k*57)%240,3+2*math.sin(t*3+k),'fff6c9')
        yy=300-70*ez((ng-.3)/.7); circ(c,370,yy,62,'ffe89a'); c.save(); c.translate(370,yy); face(c,t,5,20,-6,7,0,'ffc27a'); mouth(c,16,sing(t)*.7,13); c.restore()
    c.restore(); col(c,'ffffff'); c.rectangle(348,132,14,286); c.rectangle(212,268,286,14); c.fill()
    for s,x in ((1,170),(-1,540)): c.move_to(x,100); c.curve_to(x+s*110,200,x+s*20,330,x+s*70,460); c.line_to(x-s*10,460); c.line_to(x-s*10,100); c.close_path(); col(c,'ff8fb3'); c.fill()
    # shelf
    box(c,1500,300,360,22,10,'c98a55')
    box(c,1530,190,62,110,16,'8a5bd6'); box(c,1545,165,32,30,8,'5b3aa0'); box(c,1612,215,70,85,16,'3fa66a'); box(c,1630,190,34,28,8,'2b7d4c')
    for k,h in enumerate(('ff8fb3','ffd84a','5cc3f0')): box(c,1710,268-k*34,130,34,16,h)
    # rug
    ell(c,960,905,820,95,mh('ff8fb3','a86aa8',ng*.6)); ell(c,960,905,760,78,mh('ffc2d6','c58fc0',ng*.6))
def arm(c,x0,y0,x1,y1,h,w=52): c.move_to(x0,y0); c.curve_to(x0,y0+20,(x0+x1)/2,max(y0,y1)+30,x1,y1); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(w); col(c,h); c.stroke()
def foams(c,f,t,front):
    if f<=.01: return
    r=random.Random(3 if front else 8)
    for k in range(26):
        x=480+k*39; R=(26+r.random()*(20 if front else 34))*(.35+.65*f); y=(560 if front else 545)-(6 if front else 34)*f*(1+.5*math.sin(k*.7))+4*math.sin(t*2+k)
        circ(c,x,y,R,'ffffff' if (k%3) else 'e6f7ff')
def inwin(t,w): return w[0]<=t<w[1]
def scrub(t): return math.sin(beatph(t)*pi*2)
def frame(t,surf):
    c=C.Context(surf); o=sing(t); ng=ez((t-86)/9); p=pulse(t); cx,cy,z=cam(t); c.save(); c.translate(W/2,H/2); c.scale(z,z); c.translate(-cx,-cy)
    room(c,t,ng); f=foam(t)
    # shower + tap behind tub
    limb(c,1440,560,1440,230,20,'aab6cf'); limb(c,1440,230,1330,230,20,'aab6cf')
    tap=inwin(t,(12.2,20.5)); 
    if t<58 or t>67: pass
    c.move_to(1440,470); c.line_to(1330,470); c.line_to(1330,505); c.set_line_width(30); c.set_line_join(C.LINE_JOIN_ROUND); col(c,'8f9cc0'); c.stroke(); circ(c,1440,440,24,'f0524f'); circ(c,1440,500,20,'3aa0e8')
    if tap: limb(c,1330,520,1330,590,24,'6fcff5'); limb(c,1326,520,1326,590,8,'d8f6ff')
    # tub back
    box(c,440,520,1040,90,45,'dfe6f5'); ell(c,960,565,480,34,'8fdcff' if f>.05 else 'c3cde2'); foams(c,f,t,False)
    # boat
    if 13.5<t<87:
        a=(t-21.5)*1.7; bx,by=(960+330*math.cos(a),500+16*math.sin(a)) if t<28.2 else (1330+14*math.sin(t),500)
        if t<28.2 or not (30<t<34 or 54<t<58 or 67.5<t<71.6):
            c.save(); c.translate(bx,by-10*f+5*math.sin(t*3)); c.rotate(.08*math.sin(t*3)); s=ez((t-13.5)/.6); c.scale(s,s); limb(c,0,0,0,-110,8,'8a5a3c'); c.move_to(8,-108); c.line_to(70,-30); c.line_to(8,-30); c.close_path(); col(c,'ffd84a'); c.fill(); c.move_to(-8,-90); c.line_to(-50,-30); c.line_to(-8,-30); c.close_path(); col(c,'ffffff'); c.fill()
            c.move_to(-80,-18); c.line_to(80,-18); c.line_to(52,30); c.line_to(-52,30); c.close_path(); col(c,'f0524f'); c.set_line_width(12); c.set_line_join(C.LINE_JOIN_ROUND); c.stroke_preserve(); c.fill(); c.restore()
    def hop(w,x0,y0,x1,y1,h=330): k=cl((t-w[0])/(w[1]-w[0])); return x0+(x1-x0)*ez(k),y0+(y1-y0)*k-h*math.sin(pi*k),k
    BXX,BYY=860,335; DXX,DYY=600,355
    bob=7*math.sin(beatph(t)*pi)
    v2=49.9<t<66.1
    # jumping in (behind front of tub at the end)
    def inbear():
        tilt=-.32*ez((t-60.6)/.8)*ez((66-t)/.6); SHUT[0]=59<t<65.8
        c.save(); c.translate(BXX,BYY+bob); c.rotate(.05*math.sin(beatph(t)*pi)+tilt); c.scale(1.7,1.7)
        ell(c,0,122,78,92,'b9744a'); ell(c,0,134,50,66,'f3d3ae'); bear(c,t,o,True); c.restore(); SHUT[0]=False
    def induck():
        c.save(); c.translate(DXX,DYY-bob); c.rotate(-.05*math.sin(beatph(t)*pi)); c.scale(1.6,1.6); ell(c,0,116,70,84,'eef3fb'); duck(c,t,o,True); c.restore()
    if BO[1]<=t<OUTB[0]: inbear()
    if DO[1]<=t<OUTD[0]: induck()
    for w,fn,x0,x1,y1 in ((BO,bear,150,BXX,BYY),(DO,duck,60,DXX,DYY)):
        if inwin(t,w): x,y,k=hop(w,x0,560,x1,y1); c.save(); c.translate(x,y); c.scale(1.5,1.5); fn(c,t,o,False,0,1); c.restore()
    # arms & props when bear is in tub
    if BO[1]<=t<OUTB[0]:
        toes=inwin(t,(30.2,34.2)) or inwin(t,(67.8,71.8)); here=inwin(t,(39,43.4)) or inwin(t,(76.5,81)); F='b9744a'
        if toes:
            q=ez((t-(30.2 if t<40 else 67.8))/.4)*ez(((34.2 if t<40 else 71.8)-t)/.4)
            for s in (0,1):
                fx=1200+s*125; fy=600-185*q; ell(c,fx,fy,52,74,F); ell(c,fx,fy+16,30,38,'f3d3ae')
                for m in (-1,0,1): circ(c,fx+m*32,fy-58-(8 if m==0 else 0)+6*math.sin(t*12+m+s),17,'f3d3ae')
            sx=1262+75*scrub(t); sy=500-50*q; arm(c,BXX+110,BYY+150,sx-30,sy+20,F); sponge(c,sx,sy,.2*scrub(t))
        elif here:
            t0=39.2 if t<50 else 76.7; left=t<t0+1.85
            sx,sy=(BXX-150,BYY+110) if left else (BXX+150,BYY+110); sy+=34*scrub(t); arm(c,BXX+(110 if left else -110),BYY+165,sx,sy,F); sponge(c,sx,sy,.5*scrub(t))
        elif 49.9<t<54.2:
            left=t<52.0; s=-1 if left else 1; ex,ey=BXX+s*215,BYY+70
            c.move_to(BXX+s*95,BYY+150); c.line_to(ex,ey); c.line_to(BXX+s*150,BYY-60); c.set_line_width(54); c.set_line_join(C.LINE_JOIN_ROUND); c.set_line_cap(C.LINE_CAP_ROUND); col(c,F); c.stroke()
            sponge(c,ex+s*20,ey+20+20*scrub(t),s*.5+.2*scrub(t))
        elif 54.2<t<58.5:
            q=ez((t-54.2)/.4)*ez((58.5-t)/.4); kn=t<55.9
            for s in (0,1): ell(c,1130+s*130,610-150*q,62,95,F); ell(c,1130+s*130,570-150*q,34,30,'c98863')
            sx,sy=(1195+75*scrub(t),425) if kn else (BXX+55*scrub(t),BYY+165); arm(c,BXX+110,BYY+150,sx-20,sy+10,F); sponge(c,sx,sy,.2*scrub(t))
        else:
            up=43.4<t<49.8 or 81<t<86.4; y=BYY-40-30*p if up else BYY+120
            for s in (-1,1): arm(c,BXX+s*100,BYY+165,BXX+s*(210 if up else 165),y+(12*scrub(t)*s if up else 0),F)
    if DO[1]<=t<OUTD[0] and (81<t<86.4 or 67.8<t<71.8):
        for s in (-1,1): arm(c,DXX+s*88,DYY+165,DXX+s*(180),DYY+20-40*p,'dfe8f5',46)
    # rinse
    if 60.4<t<66.2:
        q=ez((t-60.4)/.4)*ez((66.2-t)/.4); c.save(); c.translate(0,-260*(1-q)-95); limb(c,1330,230,960,130,20,'aab6cf'); limb(c,960,130,960,160,20,'aab6cf'); c.move_to(880,205); c.line_to(1040,205); c.line_to(985,155); c.line_to(935,155); c.close_path(); col(c,'8f9cc0'); c.fill(); c.restore()
        for k in range(22): yy=(t*900+k*97)%350; limb(c,890+(k*37)%145-yy*.2,120+yy,886+(k*37)%145-yy*.2,150+yy,8,'8fdcff' if k%2 else 'ffffff')
    foams(c,f,t,True)
    # tub front
    c.move_to(455,575); c.line_to(1465,575); c.curve_to(1465,760,1400,815,1290,815); c.line_to(630,815); c.curve_to(520,815,455,760,455,575); c.close_path(); col(c,'ffffff'); c.fill()
    c.save(); c.move_to(455,575); c.line_to(1465,575); c.curve_to(1465,760,1400,815,1290,815); c.line_to(630,815); c.curve_to(520,815,455,760,455,575); c.clip(); col(c,'dfe9f8'); c.rectangle(400,760,1200,80); c.fill(); c.restore()
    box(c,430,555,1060,46,23,'f4f8ff'); c.move_to(450,600); c.line_to(1470,600); c.set_line_width(5); col(c,'cfdaee'); c.stroke()
    for x in (640,1280): ell(c,x,828,46,24,'ffcf4a')
    txt(c,'G9 KIDS',960,700,92,'3aa0e8','ffffff',.1)
    for x,h in ((600,'ff8fb3'),(720,'ffd84a'),(1200,'8a5bd6'),(1320,'3fa66a')): circ(c,x,690,22,h)
    # splashes
    for w,x in ((BO,860),(DO,600),((106.9,107),960)):
        q=(t-w[1]+.12)/.8
        if 0<q<1 and w[0]<100:
            for k in range(16): a=-pi*(k+.5)/16; r=360*q; ell(c,x+r*math.cos(a),560+r*math.sin(a)*1.1+420*q*q,20*(1-q)+5,26*(1-q)+5,'8fdcff' if k%2 else 'ffffff')
    # nose bubble
    for a,b,tx,ty in ((34.8,38.6,BXX,BYY+18),(72.3,76.1,DXX,DYY+20)):
        q=(t-a)/(b-a)
        if 0<q<1:
            k=ez(q/.42); x=tx+230*(1-k)*math.cos(k*4); y=ty+10+120*(1-k)+bob*(1 if tx==BXX else -1)*k; r=(22+44*ez(q/.6)); 
            if q<.88: bub(c,x,y-20*k,r)
            else:
                for m in range(8): an=m*pi/4; e=(q-.88)/.12; limb(c,x+(50+40*e)*math.cos(an),y-20+(50+40*e)*math.sin(an),x+(70+50*e)*math.cos(an),y-20+(70+50*e)*math.sin(an),8,'ffffff')
    # out of the tub: towels
    for w,fn,x1,h,h2,hd in ((OUTB,bear,1230,'5cc3f0','3aa0e8',0),(OUTD,duck,700,'ff8fb3','f0628f',1)):
        if t<w[0]: continue
        k=cl((t-w[0])/1); x0,y0=((BXX,BYY),(DXX,DYY))[hd]; y1=640; x=x0+(x1-x0)*ez(k); y=y0+(y1-y0)*k-260*math.sin(pi*k)-(0 if k<1 else abs(math.sin(beatph(t)*pi))*16*(1 if t<98.5 else .3)); wrap=ez((t-94.5-hd*.4)/1.3)
        c.save(); c.translate(x,y); c.scale(1.5,1.5); SHUT[0]=t>104 and t<106.6
        if wrap>0:
            c.save(); c.arc(0,-8,98,0,2*pi); c.restore(); col(c,h2,wrap); c.fill()
        fn(c,t,o,False,1 if 107<t else 0,0)
        if k>=1 and wrap<.5:   # drying
            tt=t-90; side=scrub(t); yy=120 if t<92 else 158; c.save(); c.translate((76 if t<92 else 30)*(1 if side>0 else -1),yy); c.rotate(.2*side); box(c,-46,-24,92,56,16,h); box(c,-46,8,92,9,4,'ffffff'); c.restore()
        if wrap>0:
            c.save(); c.rectangle(-140,40,280,150*wrap); c.clip(); c.move_to(-52,46); c.curve_to(-110,90,-104,150,-92,176); c.line_to(92,176); c.curve_to(104,150,110,90,52,46); c.close_path(); col(c,h); c.fill(); c.move_to(0,50); c.line_to(26,176); c.set_line_width(7); col(c,h2); c.stroke(); box(c,-92,146,184,12,6,'ffffff'); c.restore()
            c.save(); c.scale(1,1); face_o=o; c.restore()
        c.restore(); SHUT[0]=False
    # drain swirl inset
    q=back((t-86.7)/.5)*ez((90.2-t)/.4)
    if 86.7<t<90.2 and q>.01:
        c.save(); c.translate(1560,560); c.scale(q,q); circ(c,0,0,200,'ffffff'); circ(c,0,0,180,'8fdcff'); 
        for m in range(4):
            c.new_path()
            for j in range(60): a=m*pi/2-t*7+j*.13; r=170*(1-j/62); (c.line_to if j else c.move_to)(r*math.cos(a),r*math.sin(a))
            c.set_line_width(14); c.set_line_cap(C.LINE_CAP_ROUND); col(c,'ffffff' if m%2 else '3aa0e8'); c.stroke()
        circ(c,0,0,30,'3b4a7a'); c.restore()
    # floating bubbles
    dens=[(16.4,21.6,26),(43.4,50,46),(62.6,67,30),(81,87,46),(106.8,112,34)]; n=10 if t>15 else 4
    for a,b,m in dens:
        if a-.3<t<b+1: n=max(n,int(m*ez((t-a+.3)/.8)*ez((b+1-t)/1)))
    for k in range(n):
        r=random.Random(k); sp=.09+.09*r.random(); q=(t*sp+r.random())%1; x=120+1680*r.random()+40*math.sin(t*1.3+k); y=860-900*q; R=(14+40*r.random())*min(1,q*6)
        tint=None
        if 62.6<t<67: tint='ff6b7d' if k%2 else '4a8fff'
        elif 43.4<t<50 or 81<t<87: tint=('ff9ac0','ffe37a','9adf8f','8fc3ff',None)[k%5]
        bub(c,x,y,R,tint)
    c.restore()
    # number pops / words
    pops=[(50.0+1.9,'One!','ff7a3d',1300),(52.45,'Two!','2f9bff',1300)]
    for i,l in enumerate(L):
        for w in l:
            q=w[0].lower().strip('!,.')
            if i in (5,6,8,13,14,16,21) and q in ('splish','splash'): pops.append((w[1],q.capitalize()+'!','2f9bff' if q=='splish' else '8a5bd6',620 if q=='splish' else 1130))
            if i in (7,15) and q=='scrub': pops.append((w[1],'Scrub!','ff7a3d',560 if w[1]<(41 if i==7 else 78.6) else 1330))
    for s,w,h,x in pops:
        k=(t-s)/.95
        if 0<=k<1: txt(c,w,x,205-40*k,130,'ffffff',h,.3,max(.01,back(k*3.2)*ez((1-k)*4)),.07*(1 if x<900 else -1))
    q=back((t-1)/.6)*ez((7.7-t)/.3)
    if t>1 and q>.01: txt(c,'Splish Splash',960,240,170,'ffffff','2f6fd0',.2,q,.02*math.sin(t*4)); txt(c,'Bubble Bath',960,430,200,'ffd84a','2f6fd0',.2,q,-.02*math.sin(t*4))
    q=back((t-8.15)/.45)*ez((11.6-t)/.3)
    if t>8.15 and q>.01: txt(c,'G9 Kids!',960,320,250,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*6))
    q=back((t-108.3)/.6)
    if t>108.3: txt(c,'Bye bye!',960,170,190,'ffd84a','2f6fd0',.2,q,.03*math.sin(t*4)); txt(c,'G9 Kids',960,330,120,'ffffff','ff7a3d',.22,max(.01,back((t-108.9)/.6)) if t>108.9 else .01)
    # lyrics
    for i,l in enumerate(L):
        if i==0 or t>108.3: continue
        s=l[0][1]-.25; e=min(l[-1][2]+.9,(L[i+1][0][1]-.25) if i+1<len(L) else 1e9)
        if s<=t<e:
            sz=92; ws=[w[0] for w in l]; sp=twidth(c,'n n',sz)-2*twidth(c,'n',sz); wd=[twidth(c,w,sz) for w in ws]; xx=960-(sum(wd)+sp*(len(ws)-1))/2
            for w,k in zip(l,wd):
                on=w[1]-.03<=t; q=math.exp(-max(0,t-w[1])*6) if on else 0; txt(c,w[0],xx+k/2,1000-14*q,sz,'ffd84a' if on else 'ffffff','1d2b5a',.22,1+.13*q); xx+=k+sp
    c.save(); s=128/1482; c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
    f=min(ez(t/.5),ez((DUR-t)/.8))
    if f<1: c.set_source_rgba(1,1,1,1-f); c.paint()
    surf.flush()
SF=C.ImageSurface(C.FORMAT_RGB24,W,H)
def arr(t): frame(t,SF); return np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for t in map(float,sys.argv[2:]): cv2.imwrite(f'st_{t:06.1f}.jpg',arr(t)[...,:3])
    else:
        a,b,out=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(arr(k/FPS).tobytes())
        p.stdin.close(); p.wait()
