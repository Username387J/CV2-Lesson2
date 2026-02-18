import cv2
import numpy as np
img1=cv2.imread("tom-and-jerry.jpeg")
cv2.imshow("Original Image",img1)

kernel=np.ones((2,2),np.uint8)
print(kernel)

erosion=cv2.erode(img1,kernel)
cv2.imshow("Eroded Image",erosion)

kernel1=np.ones((6,6),np.uint8)
print(kernel1)

erosion1=cv2.erode(img1,kernel1)
cv2.imshow("Extra Eroded Image",erosion1)

cv2.waitKey(0)
cv2.destroyAllWindows()