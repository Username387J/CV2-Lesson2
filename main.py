import cv2
image1=cv2.imread("boy.png")
image2=cv2.imread("pikachu.png")
#.5 and .4 are weights to be multiplied for each pixel,
#0 is gammaa_value(measurements of light)

addImg=cv2.addWeighted(image1,0.5,image2,0.4,0)
cv2.imshow("Output",addImg)






cv2.waitKey(0)
cv2.destroyAllWindows()