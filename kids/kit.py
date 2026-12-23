# Shared extras for G9 Kids videos: lyrics strip, logo, camera, render loop.
import kidlib as K
from kidlib import *
FIX=lambda s:s.replace('(','').replace(')','').replace('"','')
def lyrics(c,t,L,skip=(0,),until=1e9,sz=92,col2=None,y=1000):
    for i,l in enumerate(L):
        if i in skip or t>until: continue
        s=l[0][1]-.25; e=min(l[-1][2]+.9,(L[i+1][0][1]-.25) if i+1<len(L) else 1e9)
        if s<=t<e:
            ws=[FIX(w[0]) for w in l]; z=sz
            while sum(twidth(c,w,z) for w in ws)+(len(ws)-1)*z*.27>1700: z-=2
            sp=twidth(c,'n n',z)-2*twidth(c,'n',z); wd=[twidth(c,w,z) for w in ws]; xx=960-(sum(wd)+sp*(len(ws)-1))/2; kid=False
            for w,s0,k in zip(l,ws,wd):
                if '(' in w[0]: kid=True
                on=w[1]-.03<=t; q=math.exp(-max(0,t-w[1])*6) if on else 0
                txt(c,s0,xx+k/2,y-14*q,z,((col2 if kid and col2 else 'ffd84a') if on else 'ffffff'),'1d2b5a',.22,1+.13*q*min(1,4/len(s0))); xx+=k+sp
                if ')' in w[0]: kid=False
def logo_fade(c,t,DUR,fade=(1,1,1)):
    c.save(); s=128/1482; c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
    f=min(ez(t/.5),ez((DUR-t)/.8))
    if f<1: c.set_source_rgba(*fade,1-f); c.paint()
def camera(CAM,t):
    for (a,*p),(b,*q) in zip(CAM,CAM[1:]):
        if a<=t<=b: k=ez((t-a)/(b-a)); return [u+(v-u)*k for u,v in zip(p,q)]
    return CAM[-1][1:]
def show(a,b,t,i=.5,o=.3): return max(0,back((t-a)/i)*ez((b-t)/o)) if a<t<b else 0
def pop(c,t,s,w,h,x,y=205,sz=130,d=.95):
    k=(t-s)/d
    if 0<=k<1: txt(c,w,x,y-40*k,sz,'ffffff',h,.3,max(.01,back(k*3.2)*ez((1-k)*4)),.07*(1 if x<900 else -1))
def arm(c,x0,y0,x1,y1,h,w=48): c.move_to(x0,y0); c.curve_to(x0,y0+20,(x0+x1)/2,max(y0,y1)+30,x1,y1); c.set_line_cap(C.LINE_CAP_ROUND); c.set_line_width(w); col(c,h); c.stroke()
SF=C.ImageSurface(C.FORMAT_RGB24,W,H)
def main(frame,argv):
    def arr(t): frame(t,SF); SF.flush(); return np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)
    if argv[1]=='still':
        for t in map(float,argv[2:]): cv2.imwrite(f'st_{t:06.1f}.jpg',arr(t)[...,:3])
    else:
        a,b,out=int(argv[2]),int(argv[3]),argv[4]
        p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr0','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-threads','1','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
        for k in range(a,b): p.stdin.write(arr(k/FPS).tobytes())
        p.stdin.close(); p.wait()
