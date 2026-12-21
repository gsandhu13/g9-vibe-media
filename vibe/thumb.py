import render as r,cv2,numpy as np
i=[k for k,(n,_,_) in enumerate(r.SC) if n=='lantern'][0]; r.draw_to(i,1)
fr=r.BG.copy()
c=cv2.resize(r.strip[:,i*1200+400:i*1200+800],None,fx=1.62,fy=1.62,interpolation=cv2.INTER_CUBIC)[:1036]; c=cv2.dilate(c,np.ones((3,3),np.uint8))
big=cv2.resize(r.GB,(1500,1500)); 
x0,y0=1180,30; cx=x0+int((640+20-400)*1.62); cy=y0+int(350*1.62)
r.GB2=big; r.add(fr,big,cx,cy,1.25)
c=c[:,40:]; x0+=40
c=c[:, :1920-x0]; reg=fr[y0:y0+c.shape[0],x0:x0+c.shape[1]]
reg[:]=cv2.add(reg,cv2.merge([cv2.convertScaleAbs(c,alpha=float(k)) for k in r.CREAM])[:reg.shape[0]])
f='900Black/Fraunces_900Black.ttf'
for t,y,col in (('PORCH',120,(205,232,246)),("LIGHT",330,(70,170,255)),('BURNING',540,(205,232,246))): r.put(fr,r.mask(t,r.font(f,204)),90,y-40,1,col)
r.put(fr,r.mask('“Dad, you left it on for me”',r.font(r.MED,66)),92,850,1,(205,232,246))
h,w=r.lg.shape[:2]; q=fr[44:44+h,1920-56-w:1920-56]; q[:]=(q*(1-r.LA)+r.LC).astype(np.uint8)
cv2.imwrite('thumb.jpg',cv2.resize(fr,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
