import importlib.util
sp=importlib.util.spec_from_file_location('abcsong','abc_picnic.py'); b=importlib.util.module_from_spec(sp); sp.loader.exec_module(b)
from abckit import *
c=C.Context(SF); b.world(c,3.0,0.0); blanket(c,60,1860,900,1100,'ff8f8f')
for q,x,y,s,f in ((0,960,1065,1.35,apple),):
    fr(c,330,1060,2.15,3,'bear',1,'u',(105,40)); fr(c,1590,1060,2.15,3,'duck',1,(-105,40),'u'); c.save(); c.translate(x,y); c.scale(s,s); f(c,3,1); c.restore()
for j,h in enumerate('ABC'): txt(c,h,560+j*340,265+(0 if j==1 else 20),470,LC[(0,1,3)[j]],'ffffff',.17,1,(-.06,0,.06)[j])
s=128/1482; c.save(); c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
SF.flush(); cv2.imwrite('thumb.jpg',cv2.resize(np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)[...,:3],(1280,720),interpolation=3),[1,93])
