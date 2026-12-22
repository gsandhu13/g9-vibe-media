import penguins as b
from kit import *
b.lyrics=lambda *a,**k:None; b.txt=lambda *a,**k:None; b.pop=lambda *a,**k:None; b.sing=lambda t:1; b.fish=lambda *a:None
c=C.Context(SF); c.save(); b.frame(105.2,SF); 
SF.flush(); a=np.frombuffer(SF.get_data(),np.uint8).reshape(1080,1920,4)[...,:3].copy()
big=cv2.resize(a[330:880,240:1680],(1920,733),interpolation=cv2.INTER_AREA) if 0 else None
b.logo_fade=lambda *a:None
b.frame(105.2,SF); SF.flush(); a=np.frombuffer(SF.get_data(),np.uint8).reshape(1080,1920,4).copy()
z=1.2; M=np.float32([[z,0,960-960*z],[0,z,1010-800*z]]); a=cv2.warpAffine(a,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
out=C.ImageSurface.create_for_data(bytearray(a.tobytes()),C.FORMAT_RGB24,1920,1080); c=C.Context(out)
word='12345'; 
for i in range(5): txt(c,str(i+1),960+(i-2)*290*z,300,300,'ffffff',b.SC[i] if i!=1 else 'e59a00',.24)
import kidlib as K
s=128/1482; c.save(); c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
out.flush(); a=np.frombuffer(out.get_data(),np.uint8).reshape(1080,1920,4)[...,:3]
cv2.imwrite('thumb.jpg',cv2.resize(a,(1280,720),interpolation=3),[1,93])
