import fruit as b
from kit import *
b.lyrics=lambda *a,**k:None; b.txt=lambda *a,**k:None; b.sing2=lambda t,w:1; b.camera=lambda C,t:(960,470,1.12)
b.frame(86.6,SF); c=C.Context(SF)
word='RAINBOW'; z=240; wd=[twidth(c,h,z) for h in word]; x=930-sum(wd)/2
for j,(h,w) in enumerate(zip(word,wd)): txt(c,h,x+w/2,962-8*math.sin(j),z,(b.COLS+['f0433f'])[j],'ffffff',.24); x+=w
SF.flush(); a=np.frombuffer(SF.get_data(),np.uint8).reshape(1080,1920,4)[...,:3]
cv2.imwrite('thumb.jpg',cv2.resize(a,(1280,720),interpolation=3),[1,93])
