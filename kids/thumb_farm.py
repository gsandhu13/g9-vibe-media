import farm as b
from farmkit import *
b.lyrics=lambda *a,**k:None; b.sing=lambda t:1; b.show=lambda *a,**k:0; lf=b.logo_fade; b.logo_fade=lambda *a:None
b.SUNX=-900
b.txt=lambda *a,**k:None
import farmkit as fk
fr=b.show
b.frame(101.79,SF); SF.flush(); a=np.frombuffer(SF.get_data(),np.uint8).reshape(1080,1920,4).copy()
M=np.float32([[1,0,0],[0,1,50]]); a=cv2.warpAffine(a,M,(1920,1080),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); out=C.ImageSurface.create_for_data(bytearray(a.tobytes()),C.FORMAT_RGB24,1920,1080); c=C.Context(out)
txt(c,'Moo!',300,170,190,'ffffff','a8673a',.24,1,-.06); txt(c,'Oink!',830,150,190,'ffffff','ee5f86',.24,1,.03); txt(c,'Baa!',1340,170,190,'ffffff','2f7bea',.24,1,.05)
s=128/1482; c.save(); c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
out.flush(); a=np.frombuffer(out.get_data(),np.uint8).reshape(1080,1920,4)[...,:3]
cv2.imwrite('thumb.jpg',cv2.resize(a,(1280,720),interpolation=3),[1,93])
