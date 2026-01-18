import cv2

image = cv2.imread("leaf.jpg")
image = cv2.resize(image, (400, 400))

image2 = cv2.putText(image,"hello leaf" ,(200, 200), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)

cv2.imshow("text", image2)
cv2.waitKey(0)
cv2.destroyAllWindows()
