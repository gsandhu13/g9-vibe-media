import cv2,numpy as np,news as n
from cine import *
fr=np.zeros((1080,1920,3),np.uint8); T=n.TI or n.tiles()
def put(k,pts,crop=(0,0,1920,790)):
    x,y,w,h=crop; im=T[k][y:y+h,x:x+w]; p=np.float32(pts); M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[p[:,0].min(),p[:,1].min()],[p[:,0].max(),p[:,1].min()],[p[:,0].max(),p[:,1].max()],[p[:,0].min(),p[:,1].max()]])); o=cv2.warpPerspective(im,M,(1920,1080),flags=cv2.INTER_AREA); m=np.zeros((1080,1920),np.uint8); cv2.fillPoly(m,[p.astype(int)],255,cv2.LINE_AA); a=m[...,None]/255; fr[:]=(fr*(1-a)+o*a).astype(np.uint8)
def st(k,t):
    f=n.scene(t,k,False); return f
A=st('1',n.B['1a'][1]-1.2)[60:850]; T['1']=A; T['2']=st('2',n.B['2b'][0]+1)[110:900]
put('4',[(0,0),(700,0),(560,620),(0,620)],(560,0,800,709)); put('1',[(700,0),(1340,0),(1200,620),(560,620)],(420,60,780,730)); put('2',[(1340,0),(1920,0),(1920,620),(1200,620)],(480,40,900,750))
for a,b in (((700,0),(560,620)),((1340,0),(1200,620))): cv2.line(fr,a,b,(255,255,255),14,cv2.LINE_AA)
s=C.ImageSurface(C.FORMAT_RGB24,1920,1080); z=np.frombuffer(s.get_data(),np.uint8).reshape(1080,1920,4); z[...,:3]=fr; s.mark_dirty(); c=C.Context(s)
c.rectangle(0,620,1920,460); n.col(c,'d4142a'); c.fill(); c.rectangle(0,612,1920,16); n.col(c,'ffffff'); c.fill()
n.T(c,'TOP 5 WORLD NEWS',960,820,190,'ffffff','black','m',maxw=1780); n.T(c,'BOTH SIDES + WHAT IT MEANS',960,985,120,'ffe27a','black','m',maxw=1700)
n.logo2(c); s.flush(); cv2.imwrite('thumb.jpg',cv2.resize(z[...,:3],(1280,720),interpolation=cv2.INTER_AREA),[1,92])
