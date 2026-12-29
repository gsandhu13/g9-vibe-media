import country
from hayfield_cine import *
import hayfield_cine as m
if VERT:
    fr,e=m.s_front(46.75); fr=grade(fr,.25,bloom=.08); text(fr,'NEW COUNTRY LOVE SONG',font('punch',78),cx,372,'ffffff'); [text(fr,w,font('title',z),cx,y,h) for w,z,y,h in (('Hayfield',200,462,'ffd070'),('Ballroom',200,660,'fffaf0'))]
else:
    fr,e=m.s_front(46.75); k=1.22; fr=cv2.warpAffine(fr,np.float32([[k,0,-cx*k+W*.715],[0,k,-H*.60*k+H*.60]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT); fr=grade(fr,.25,bloom=.08)
    o=np.interp(np.arange(W)/W,[0,.40,.56],[.50,.62,1])[None,:,None]; fr=(fr*o).astype(np.uint8)
    text(fr,'Hayfield',font('title',204),64,262,'ffd070',anchor='l'); text(fr,'Ballroom',font('title',204),64,478,'fffaf0',anchor='l')
logo(fr); cv2.imwrite('cover.jpg' if VERT else 'thumb.jpg',fr if VERT else cv2.resize(fr,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
