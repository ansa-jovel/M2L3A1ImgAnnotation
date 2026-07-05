import cv2
import matplotlib.pyplot as plt

imagepath = "example.jpg"
image= cv2.imread(imagepath)


imgrgb=cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

ht,wt,ch = imgrgb.shape

print("Shape of the image " ,imgrgb.shape)


#first rectangle 
rect1width =150
rect1ht = 150
topleft=(20,20)
bottomright =(topleft[0]+rect1width, topleft[1]+rect1ht)

cv2.rectangle(imgrgb, topleft, bottomright, (0,255,255),3)

#second rectangle
rect2width =200
rect2ht = 150
topleft2=(wt-rect2width-20,ht-rect2ht-20)
bottomright2 =(topleft2[0] + rect2width, topleft2[1] + rect2ht)

cv2.rectangle(imgrgb, topleft2, bottomright2, (255,0,255),3)

#center of first rect
center1_x = topleft[0] + rect1width//2
center1_y = topleft[1] + rect2ht//2

#centre of 2nd rect
center2_x = topleft2[0] + rect2width//2
center2_y = topleft2[1] + rect2ht//2

#draw circle 1
cv2.circle(imgrgb,(center1_x,center1_y), 15, (0,255,0),1)

#draw circle 2
cv2.circle(imgrgb,(center2_x,center2_y), 15, (0,255,0),1)

#draw connecting linr
cv2.line(
    imgrgb,
    (center1_x,center1_y),
    (center2_x,center2_y),
    (0,255,0),
    3
)

#selecting a font
font = cv2.FONT_HERSHEY_SIMPLEX

#label 1
cv2.putText(
    imgrgb,
    "Region 1",
    (topleft[0],topleft[1]-10),
    font,
    0.7,
    (0,0,0),
    2,
    cv2.LINE_AA
)

#more labels
cv2.putText(imgrgb, 'Region 2', (topleft2[0], topleft2[1] - 10), font, 0.7, (255, 255, 255), 2, cv2.LINE_AA) 

cv2.putText(imgrgb, 'Center 1', (center1_x - 40, center1_y + 40), font, 0.6, (0, 255, 0), 2, cv2.LINE_AA)

cv2.putText(imgrgb, 'Center 2', (center2_x - 40, center2_y + 40), font, 0.6, (0, 255, 0), 2, cv2.LINE_AA)



#start point of arrow
arrow_start = (
    wt-50,
    20
)

#end point of arrow
arrow_end = (
    wt-50,
    ht-20
)

#downward arrow 
cv2.arrowedLine(
    imgrgb,
    arrow_start,
    arrow_end,
    (255,255,0),
    3,
    tipLength=0.05
)

#upward arrow
cv2.arrowedLine(
    imgrgb,
    arrow_end,
    arrow_start,
    (255,255,0),
    3,
    tipLength=0.05
)

#add height label 
height_label_position = (
    arrow_start[0]-150,
    (arrow_start[1]+arrow_end[1])//2
)

plt.figure(figsize=(12,8))
plt.imshow(imgrgb)
plt.show()