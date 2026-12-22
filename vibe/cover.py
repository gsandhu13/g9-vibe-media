import sys,porch_cine as p
from cine import *
fr,e=p.shot(0,50); fr=grade(fr,.4); text(fr,'NEW SONG',font('punch',84),540,430,'ffc35a')
for i,w in enumerate(('Porch Light','Burning')): text(fr,w,font('title',150),540,535+i*165,'fff3df')
logo(fr); cv2.imwrite('porch-light-cover.jpg',fr,[1,93])
