from threedots_cine import *
import threedots_cine as m
_d=m.dots
m.dots=lambda *a,**k:_d(*a,**{**k,'mode':'hold'})
s_sky=lambda t:m.sky_(t,False)
fr,e=(s_dawn(110.5) if VERT else s_sky(1.45)); fr=grade(fr,.35,bloom=-.18 if VERT else .16)
if VERT:
    text(fr,'NEW SONG',font('punch',92),cx,300 if False else 800,'ffffff'); [text(fr,w,font('title',186),cx,890+j*180,h) for j,(w,h) in enumerate((('Three','fff6e0'),('Dots','ffd98f')))]
else: [text(fr,w,font('title',226),80,46+j*204,h,anchor='l') for j,(w,h) in enumerate((('Three','fffaf0'),('Dots','ffd98f')))]
logo(fr); cv2.imwrite('cover.jpg' if VERT else 'thumb.jpg',fr if VERT else cv2.resize(fr,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
