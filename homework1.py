import cv2
image=cv2.imread("dj.png")
image1=cv2.imread("moon.jpg")

addImage=cv2.addWeighted(image,0.6,image1,0.7,0)
cv2.imshow("Added Image",addImage)

cv2.waitKey(0)
cv2.destroyAllWindows()
