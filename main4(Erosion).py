import cv2
import numpy as np
image=cv2.imread("pikachu.png")
cv2.imshow("Original Image",image)

kernel=np.ones((3,3),np.uint8)
print(kernel)

erosion=cv2.erode(image,kernel)
cv2.imshow("Eroded Image",erosion)

kernel1=np.ones((5,5),np.uint8)
print(kernel1)

erosion1=cv2.erode(image,kernel1)
cv2.imshow("Extra Eroded Image",erosion1)

cv2.waitKey(0)
cv2.destroyAllWindows()