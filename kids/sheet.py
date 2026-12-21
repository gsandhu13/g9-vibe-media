import cv2,glob,numpy as np
t=[cv2.resize(cv2.imread(x),(640,360),interpolation=3) for x in sorted(glob.glob('st_*.jpg'))]
while len(t)%3:t.append(t[0]*0)
cv2.imwrite('contact.jpg',np.vstack([np.hstack(t[i:i+3]) for i in range(0,len(t),3)]))
