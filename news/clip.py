"""vertical snippet: python3 clip.py <story> <firstid> <lastid> "line1|line2" out.mp4 [still]"""
import sys,subprocess,soundfile as sf,numpy as np
import news as n
from news import *
st_,i0,i1,head,out=sys.argv[1:6]; a=at(i0,{'1a':'Iran blames','4a':'The US'}[i0])-.08; b=B[i1][1]+.25; EC=float(sf.info('cta.wav').duration)+1.1; D=b-a+EC; L=head.split('|')
S=C.ImageSurface(C.FORMAT_RGB24,1080,1920)
def fr(t):
    c=C.Context(S); lin(c,0,0,0,1920,[(0,'1a1f45',1),(1,'0a0c1c',1)]); c.paint(); T_=min(a+t,b-.05); im=scene(T_,st_,False); im=cv2.resize(im,(1080,608),interpolation=cv2.INTER_AREA); A=np.frombuffer(S.get_data(),np.uint8).reshape(1920,1080,4); S.flush(); A[620:1228,:,:3]=im; S.mark_dirty()
    c.rectangle(0,612,1080,8); c.rectangle(0,1228,1080,8); col(c,'ffffff'); c.fill()
    box(c,60,230,330,86,10,'d4142a',sh=0); T(c,'G9 NEWS',225,292,58,'ffffff','black','m',maxw=300); T(c,'Dec 22, 2026',416,290,42,'ffffff','sans')
    s=150/n._lgs.get_height() if n._lgs else 0
    if not n._lgs: n._lgs=C.ImageSurface.create_from_png('logo.png'); s=150/n._lgs.get_height()
    c.save(); c.translate(1040-n._lgs.get_width()*s,190); c.scale(s,s); c.set_source_surface(n._lgs,0,0); c.paint(); c.restore()
    for i,l in enumerate(L): T(c,l,60,440+i*98,86,'ffe27a' if i else 'ffffff','black',maxw=960)
    e=t-(b-a)
    if e<0:
        for x,p,q in SUB:
            if p-.05<=T_<q-.02:
                for i,l in enumerate(wrap(c,x,'black',70,960)): T(c,l,540,1345+i*88,70,'ffffff','black','m')
    if e>-.1:
        k=on(t,b-a-.1,.35); c.rectangle(0,330,1080,1590); col(c,'0f1330',1*k); c.fill()
        def card(): T(c,'5 world stories.',0,-300,96,'ffffff','black','m'); T(c,'Both sides of each.',0,-190,84,'ffe27a','black','m',maxw=960); box(c,-450,-90,900,170,85,'e11b22',sh=0); poly(c,[(-385,-45),(-385,35),(-315,-5)],'ffffff'); T(c,'Watch the full video',50,18,66,'ffffff','black','m',maxw=690); T(c,'G9 Media World',0,215,92,'ffffff','black','m'); T(c,'on YouTube',0,300,64,'ffffff','sans','m')
        scaled(c,540,900,pop(t,b-a,.5),card)
        T(c,'Voice and pictures made with AI tools',540,1430,34,'ffffff','sans','m',.8*k)
    S.flush(); return A[...,:3].copy()
if len(sys.argv)>6:
    for t in (.6,(b-a)*.55,(b-a)*.93,D-1): cv2.imwrite(f'cl_{st_}_{t:05.1f}.jpg',fr(t))
    sys.exit()
m,R=sf.read('song.wav'); bed,_=sf.read('bed.wav'); v,r2=sf.read('cta.wav'); x=np.zeros((int(D*R),2)); k=int((b-a)*R); i=int(a*R); x[:k]=m[i:i+k]; f=int(.15*R); x[k-f:k]*=np.linspace(1,0,f)[:,None]; g=bed[i+k-f:i+k-f+len(x)-(k-f)]; x[k-f:k-f+len(g)]+=g*.32; vv=np.interp(np.arange(int(len(v)/r2*R))/R,np.arange(len(v))/r2,v); o=k+int(.25*R); x[o:o+len(vv)]+=vv[:len(x)-o,None]; sf.write(out+'.wav',np.clip(x,-1,1),R)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-i',out+'.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-af',f'afade=t=out:st={D-0.8}:d=0.8,loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
for j in range(int(D*30)): p.stdin.write(fr(j/30).tobytes())
p.stdin.close(); assert p.wait()==0; print(out,D)
