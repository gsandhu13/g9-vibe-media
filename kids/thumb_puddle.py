from puddle import *
c=C.Context(SF); t=3.0; sky(c,'4fb0f0','dff4ff')
for k,(h,*_) in enumerate(RC): c.new_sub_path(); c.arc(960,900,900-k*52,pi,2*pi); c.set_line_width(53); col(c,h); c.stroke()
hill(c,800,14,300,0,'8fd97e'); hill(c,880,8,330,2,'78c862'); puddle(c,960,985,900,92,t,'7fd0f5')
for x,k,s,y in ((400,'bear',2.0,860),(1520,'duck',2.0,860),(960,'cat',2.25,890)): kid(c,x,y,s,t,k,1,'u','u',(0,10),(x-960)/9000)
for j,x in enumerate((400,960,1520)): splash(c,x,985,.34,0,1.7,seed=j,n=16)
txt(c,'Puddle Jump!',850,140,230,'ffd84a','1d4fb0',.2,1,-.02)
s=128/1482; c.save(); c.translate(W-56-1226*s,40); box(c,-16,-14,1226*s+32,156,26,'24356f'); c.scale(s,s); c.set_source_surface(logo,0,0); c.paint(); c.restore()
SF.flush(); cv2.imwrite('thumb.jpg',cv2.resize(np.frombuffer(SF.get_data(),np.uint8).reshape(H,W,4)[...,:3],(1280,720),interpolation=3),[1,93])
