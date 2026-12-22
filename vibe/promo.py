"""Vertical snippet from any FINISHED 16:9 video (G9 Kids songs, older lyric videos):
VERT=1 python3 promo.py video.mp4 start end "Song title" "G9 Kids on YouTube" "NEW KIDS SONG" out.mp4   (still: add STILL=t1,t2)
Pick the catchiest full chorus, 15-28 s, starting on a sung line. The last 3.5 s show the end card."""
import sys,os,subprocess,cv2,numpy as np
from cine import *
v,a,b,title,where,head,out=sys.argv[1:8]; a,b=float(a),float(b); cap=cv2.VideoCapture(v); r=cap.get(5); cap.set(cv2.CAP_PROP_POS_MSEC,a*1000); n=round((b-a)*r)
st=[float(x) for x in os.environ.get('STILL','').split(',') if x]; T=out[:-4]+'.tmp.mp4'
p=None if st else subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r',str(r),'-i','-','-ss',str(a),'-t',str(b-a),'-i',v,'-map','0:v','-map','1:a','-c:v','libx264','-preset','veryfast','-crf','19','-pix_fmt','yuv420p','-af',f'afade=t=in:d=0.1,afade=t=out:st={b-a-1.2}:d=1.2,loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',T],stdin=subprocess.PIPE)
f=font('title',104)
while f.getlength(title)>960: f=font('title',f.size-4)
for i in range(n):
    ok,im=cap.read()
    if not ok: break
    t=i/r
    if st and not any(abs(t-s)<.5/r for s in st): continue
    bg=cv2.resize(cv2.GaussianBlur(cv2.resize(im[:,420:1500],(108,192)),(0,0),7),(1080,1920),interpolation=cv2.INTER_CUBIC); bg=cv2.addWeighted(bg,.8,np.full_like(bg,(235,170,90)),.25,0)
    h=810; w=1440; k=cv2.resize(im,(1080,608),interpolation=cv2.INTER_AREA); y=700; bg[y-8:y+616]=255; bg[y:y+608]=k
    if t<b-a-3.5: text(bg,head,font('punch',66),540,430,'ffd84a'); text(bg,title,f,540,520,'ffffff'); text(bg,'Sing along!',font('story',76),540,1360,'ffffff')
    else: cta(bg,t,b-a-3.5,title,where)
    if st: cv2.imwrite(f'promo_{t:05.1f}.jpg',bg)
    else: p.stdin.write(bg.tobytes())
if p: p.stdin.close(); assert p.wait()==0; os.replace(T,out)
