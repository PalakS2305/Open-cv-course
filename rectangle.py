import cv2

image = cv2.imread("leaf.jpg")
image = cv2.resize(image, (400, 400))

# top-left (50,100), bottom-right (300,250)
image2 = cv2.rectangle(image, (50, 50), (300, 300), (0, 0, 255), 2)

cv2.imshow("rectangle", image2)
cv2.waitKey(0)
cv2.destroyAllWindows()
