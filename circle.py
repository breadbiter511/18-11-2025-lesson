import cv2

image1 = cv2.imread("Bicycle.jpg",cv2.IMREAD_COLOR)
center = (90,25)
radius = 30
color = (254,28,75)
thickness = 10
finalimage = cv2.circle(image1,center,radius,color,thickness)

cv2.imshow("finalimage",finalimage)
cv2.waitKey(0)