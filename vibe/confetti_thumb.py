from confetti_cine import *
import confetti_cine as m
m.FB=[f for f in m.FB if f[0]<W*.70]
if VERT:
    fr,e=m.s_boom(122.62); fr=grade(fr,.25,bloom=.08); text(fr,'NEW SONG',font('punch',96),cx,300,'ffffff'); [text(fr,w,font('title',z),cx,y,h) for w,z,y,h in (('Confetti',212,400,'ffd070'),('in My Coat',160,620,'fffaf0'))]
else:
    m.cx=W*.70; fr,e=m.s_boom(122.62); k=1.30; fr=cv2.warpAffine(fr,np.float32([[k,0,-W*.70*k+W*.735],[0,k,-H*.50*k+H*.52]]),(W,H),flags=cv2.INTER_CUBIC); fr=grade(fr,.25,bloom=.08)
    o=np.linspace(.50,1,W)**.8; o=np.clip(np.interp(np.arange(W)/W,[0,.45,.62],[.50,.62,1]),0,1)[None,:,None]; fr=(fr*o).astype(np.uint8)
    text(fr,'Confetti',font('title',246),70,262,'ffd070',anchor='l'); text(fr,'in My Coat',font('title',186),76,540,'fffaf0',anchor='l'); star(fr,1010,215,74,.25,.9)
logo(fr); cv2.imwrite('cover.jpg' if VERT else 'thumb.jpg',fr if VERT else cv2.resize(fr,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
