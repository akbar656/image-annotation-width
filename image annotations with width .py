import cv2
import matplotlib.pyplot as plt

#load the image
image = cv2.imread('example.jpg')

#convert to rgb for displaying with matplotlib
image_rgb = cv2.cvtColor(image,cv2.COLOR_BGR2RGB)

#get image dimensions
height,width,_= image_shape

#add bi-directional arrows for width visialization
arrow_start_Left = (20,height-50) #left starting point

arrow_end_right=(width-20,height-50)#right end point

#draw arrows in both directions
cv2.arrowedLine(image_rgb,arrow_start_Left,arrow_end_right,(255,0,0),3,tiplength=0.05) #leftwardarrow

#annotate the width value
width_label_position=(width//2-100,height-80) #center position slightly above the arrows

cv2.putText(image_rgb,f'Width: {width}px',width_label_position, cv2.FONT_HERSHEY_SIMPLEX,0.8,(255,0,0),2)

#save the annotated image
cv2.imwrite('output_Images/annotated_width.jpg',image_rgb)

#display the annotated image
plt.imshow(cv2.cvtColor(image_rgb,cv2.COLOR_BGR2RGB))

plt.title("Annotated image with bi-directional width arrows")

plt.axis('off')
plt.show()