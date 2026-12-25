from brush import *
c=C.Context(SF); t=33.3; rays(c,960,640,t,'8fdcf5','a9e6f9'); bubbles(c,t,16,.9,5)
big(c,'bunny',960,650,3.7,t,1,None,lambda c:(foam(c,[(-38,30),(-28,36),(-18,31),(-34,42)],4.4,t),brush(c,-14,30,.33,*BC['bunny'],.1,1,0,430)))
tooth(c,310,1010,2.5,t,1,1,pi/2,BC['panda']); tooth(c,1610,1010,2.5,t,2,1,-pi/2,None)
for x,y,r in ((120,470,60),(560,560,44),(1390,560,50),(1800,480,60)): sparkle(c,x,y,r,'fff2a8')
txt(c,'Brush Your Teeth!',850,125,196,'ffd84a','1d4fb0',.2,1,-.015)
s=128/1482; c.save(); c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
SF.flush(); cv2.imwrite('thumb.jpg',cv2.resize(np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)[...,:3],(1280,720),interpolation=3),[1,93])
