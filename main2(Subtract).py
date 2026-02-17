import cv2

image1=cv2.imread("boy.png")
image2=cv2.imread("pikachu.png")

subImg=cv2.subtract(image1,image2)

cv2.imshow("Output",subImg)

cv2.waitKey(0)
cv2.destroyAllWindows()