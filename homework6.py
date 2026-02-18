import cv2

image1=cv2.imread("tom-and-jerry.jpeg")
cv2.imshow("Origninal Image",image1)

borderImg=cv2.copyMakeBorder(image1,20,20,20,20,cv2.BORDER_CONSTANT,value=1)
cv2.imshow("Bordered Image",borderImg)

cv2.waitKey(0)
cv2.destroyAllWindows()