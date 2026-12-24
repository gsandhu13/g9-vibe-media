import dino as b
from dinokit import *
c=C.Context(SF); b.valley(c,2.0); hills(c,842,6,260,1,'76c667')
dino(c,330,1030,1.4,3,'trike',1.5,(0,60),'up',.8); dino(c,1610,1020,1.42,3,'steg',1.5,(60,0),'up',.8); dino(c,985,1070,1.72,3,'rex',2.5,(0,70),'up',.85)
fern(c,40,1130,1.1); fern(c,1890,1130,1.1)
txt(c,'STOMP!',850,165,310,'ffd84a','ee5a3a',.2,1,-.03)
s=128/1482; c.save(); c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
SF.flush(); cv2.imwrite('thumb.jpg',cv2.resize(np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)[...,:3],(1280,720),interpolation=3),[1,93])
