import cv2

image=cv2.imread("moon.jpg")
image1=cv2.imread("dj.png")

subImg=cv2.subtract(image,image1)

cv2.imshow("Output",subImg)

cv2.waitKey(0)
cv2.destroyAllWindows()