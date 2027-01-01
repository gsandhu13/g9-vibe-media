import os
from ocean_cine import *
import ocean_cine as m
if VERT:
    fr,e=m.s_burst(125.7); fr=grade(fr,.25,bloom=.05); o=np.interp(np.arange(H)/H,[0,.40,.52,.80,1],[1,1,.62,.62,.9])[:,None,None]; fr=(fr*o).astype(np.uint8)
    text(fr,'NEW ISLAND POP SONG',font('punch',80),cx,1000,'ffffff'); [text(fr,w,font('title',z),cx,y,h) for w,z,y,h in (('Ocean in the',140,1095,'fffdf4'),('Living Room',146,1262,'ffd94a'))]; logo(fr); cv2.imwrite('cover.jpg',fr,[1,93])
else:
    fr,e=m.s_burst(126.6); k=1.12; fr=cv2.warpAffine(fr,np.float32([[k,0,-W*.02],[0,k,-H*.10]]),(W,H),flags=cv2.INTER_CUBIC); fr=grade(fr,.25,bloom=.05); o=np.interp(np.arange(H)/H,[0,.55,.72,1],[1,1,.62,.55])[:,None,None]; fr=(fr*o).astype(np.uint8)
    text(fr,'Ocean in the',font('title',150),60,H-430,'fffdf4',anchor='l'); text(fr,'Living Room',font('title',215),60,H-290,'ffd94a',anchor='l'); logo(fr); cv2.imwrite('thumb.jpg',cv2.resize(fr,(1280,720),interpolation=cv2.INTER_AREA),[1,92])
