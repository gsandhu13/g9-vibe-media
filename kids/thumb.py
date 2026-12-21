import bath as b,cairocffi as C,numpy as np,cv2
b.L.clear(); b.cam=lambda t:(890,500,1.3); b.sing=lambda t:1; b.txt0=b.txt
b.frame(76.3,b.SF); c=C.Context(b.SF)
b.txt(c,'BATH TIME!',960,960,215,'ffd84a','2f6fd0',.2)
b.SF.flush(); a=np.frombuffer(b.SF.get_data(),np.uint8).reshape(1080,1920,4)[...,:3]
cv2.imwrite('thumb.jpg',cv2.resize(a,(1280,720),interpolation=3),[1,93])
