import cv2

image = cv2.imread("leaf.jpg")
image = cv2.resize(image, (400, 400))

image2 = cv2.circle(image, (50, 50), 30, (0, 0, 255), -1)

cv2.imshow("circle", image2)
cv2.waitKey(0)
cv2.destroyAllWindows()
