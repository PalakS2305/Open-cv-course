import cv2

path = input("Enter image path: ")

img = cv2.imread(path)

if img is None:
    print("Image not found. Check the path.")
    

img = cv2.resize(img, (500, 500))

print("What do you want to draw?")
print("1. Rectangle")
print("2. Circle")
print("3. Line")

choice = input("Enter your choice (1/2/3): ")

if choice == "1":
    img = cv2.rectangle(img, (50, 100), (300, 300), (0, 0, 255), 2)

elif choice == "2":
    img = cv2.circle(img, (250, 250), 80, (255, 0, 0), 2)

elif choice == "3":
    img = cv2.line(img, (50, 50), (450, 450), (0, 255, 0), 2)

else:
    print("Invalid choice")
    

# 4. Show output
cv2.imshow("Ass", img)
cv2.waitKey(0)
cv2.destroyAllWindows()
