import cv2
image = cv2.imread("flower.jpg")
if image is None:
    print("img not found")
else:
    print("img loaded")

resized = cv2.resize(image,(400,400))
cv2.imshow("Original Image",image)
cv2.imshow("Resized Image",resized)
cv2.waitKey(0)
cv2.destroyAllWindows()

