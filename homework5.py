import cv2
img=cv2.imread("tom-and-jerry.jpeg")
cv2.imshow("Original Image",img)
#3 types of blur:Gaussian median and bilateral

Gaussian = cv2.GaussianBlur(img,(7,7),0)
cv2.imshow('Gaussian BLurring',Gaussian)

median = cv2.medianBlur(img,5)
cv2.imshow('Median Blurring',median)

bilateral=cv2.bilateralFilter(img,9,75,75)
cv2.imshow("Bilateral Blurring",bilateral)

cv2.waitKey(0)
cv2.destroyAllWindows()
