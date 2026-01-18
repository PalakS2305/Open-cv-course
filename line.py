import cv2
image = cv2.imread("leaf.jpg")
image = cv2.resize(image,(400,400))
image1 = cv2.line(image,(50,100),(300,100),(255,0,255),4)
cv2.imshow("line",image)
cv2.waitKey(0)
cv2.destroyAllWindows()