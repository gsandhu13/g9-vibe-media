from halfpast_cine import *
fr,e=s_sun(5.2) if not VERT else s_sun(5.2); fr=grade(fr,.35,bloom=.2)
if VERT:
    text(fr,'NEW SONG',font('punch',92),cx,300,'ffffff'); [text(fr,w,font('title',186),cx,410+j*180,h) for j,(w,h) in enumerate((('Half Past','fff6e0'),('You','ffd34d')))]
else: [text(fr,w,font('title',262),90,H*.07+j*245,h,anchor='l') for j,(w,h) in enumerate((('Half','fff6e0'),('Past','fff6e0'),('You','ffd34d')))]
logo(fr); cv2.imwrite('cover.jpg' if VERT else 'thumb.jpg',fr if VERT else cv2.resize(fr,(1280,720),interpolation=cv2.INTER_AREA),[1,93])
