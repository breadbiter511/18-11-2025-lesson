import cv2

image1 = cv2.imread("Zoo.jpg",cv2.IMREAD_COLOR)
startingpoint = (550,350)
endingpoint = (750,350)
color = (254,28,75)
thickness = 10
finalimage = cv2.line(image1,startingpoint,endingpoint,color,thickness)
finalimage = cv2.line(image1,(550,350),(550,150),color,thickness)
finalimage = cv2.line(image1,(550,150),(750,150),color,thickness)
finalimage = cv2.line(image1,(750,150),(750,350),color,thickness)
cv2.imshow("finalimage",finalimage)
cv2.waitKey(0)