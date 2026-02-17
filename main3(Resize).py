import cv2

image1=cv2.imread("boy.png")
cv2.imshow("Original Image",image1)

#The order of dimensions is (WIDTH,HEIGHT)
resizeImg=cv2.resize(image1,(396,767))
cv2.imshow("Resized Image",resizeImg)


cv2.waitKey(0)
cv2.destroyAllWindows()