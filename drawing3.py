import cv2

image1 = cv2.imread("Bicycle.jpg",cv2.IMREAD_COLOR)
startingpoint = (60,10)
endingpoint = (110,50)
color = (254,28,75)
thickness = -1
finalimage = cv2.rectangle(image1,startingpoint,endingpoint,color,thickness)

cv2.imshow("finalimage",finalimage)
cv2.waitKey(0)
