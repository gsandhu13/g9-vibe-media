import moon as b
from moonkit import *
t=100.3; c=C.Context(SF); sky(c,t,'35409a','6674d6','c3aeee',seed=70)
b.cloudb(c,960,900,3.3,'c9cef8','b3b9f0')
moon(c,960,420,235,3.2,.0,shut=True)
y=1010; b.bed(c,1500,y+10,1.12,t,[lambda:bh_(c,t),lambda:bunnyhead(c,t,0,True)] if 0 else [lambda:b.bh(c,t),lambda:bunnyhead(c,t,0,True)],4,560)
c.save(); c.translate(400,y-190); c.scale(1.0,1.0); c.restore()
b.bed(c,420,y+10,1.12,t,[lambda:b.dh(c,t)],1,430)
for dx,s in ((-860,1.0),(-540,.9),(-200,.9),(150,.95),(480,.9),(840,1.0)): cloudb(c,960+dx,1085,s,'ffffff','e6e9fc')
for x,yy,r in ((130,520,34),(610,560,26),(1330,470,28),(1790,420,34),(1370,130,26)): star(c,x,yy,r,'ffe27a',.1)
txt(c,'Sleepy',360,200,215,'ffffff','5b62c8',.22,1,-.05); txt(c,'Moon',1420,250,0.1,'ffffff')
txt(c,'Moon',340,400,215,'ffe27a','5b62c8',.22,1,-.04)
s=128/1482; c.save(); c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
SF.flush(); cv2.imwrite('thumb.jpg',cv2.resize(np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)[...,:3],(1280,720),interpolation=3),[1,93])
