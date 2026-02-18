import cv2
image=cv2.imread("tom-and-jerry.jpeg")
cv2.imshow("2.jpg",image)

resizeImage=cv2.resize(image,(396,101))
cv2.imshow("Resized Image",resizeImage)


cv2.waitKey(0)
cv2.destroyAllWindows()