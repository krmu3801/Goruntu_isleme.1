import cv2
import numpy as np

resim=cv2.imread("fransa.jpeg")
cv2.imshow("fransa", resim)

resim2=cv2.cvtColor(resim,cv2.COLOR_BGR2HSV)

cv2.imshow("fransa2", resim2)

alt=np.array([100,150,50])
ust=np.array([140,255,255])

maske=cv2.inRange(resim2,alt,ust)

resim3=cv2.bitwise_and(resim,resim,mask=maske)
cv2.imshow("maske", resim3)
cv2.waitKey(0)
cv2.destroyAllWindows()
