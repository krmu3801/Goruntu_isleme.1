import cv2
resim=cv2.imread("balina.jpg")

cv2.line(resim,(100,100),(200,100),(0,65,243),3)
cv2.line(resim,(200,100),(150,150),(0,65,243),3)
cv2.line(resim,(150,150),(100,100),(0,65,243),3)

cv2.rectangle(resim,(100,250),(200,350),(76,123,213),3)
cv2.putText(resim,"balina",(225,100),2,3,(255,100,100))
cv2.circle(resim,(412,232),(100),(0,0,255),3)

cv2.imshow("balina", resim)
cv2.waitKey(0)
cv2.destroyAllWindows()