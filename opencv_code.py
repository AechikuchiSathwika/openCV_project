#kaggle opencv from basic to advanced

#loading necessary libraries & dataset
import cv2
import numpy as np
import matplotlib.pyplot as plt

#loading the dataset
img_paths=["monkey.jpeg"]

#read the image using OpenCV
img=cv2.imread(img_paths[0])

#convert the color from BGR to RGB for displaying using matlplotlib
img=cv2.cvtColor(img,cv2.COLOR_BGR2RGB)

#display the image using matplotlib
plt.imshow(img)
plt.title('Dog Image')
plt.axis('off')
plt.show()

img=cv2.imread(img_paths[0])

gray_img=cv2.cvtColor(imd,cv2.COLOR_BGR2RGB)

fig,axs=plt.subplots(1,2,figsize=(10,10))
axs[0].imshow(img)
axs[0].set_title('Original Image')
axs[1].imshow(gray_img,cmap='gray')
axs[1].set_title('Grayscale Image')
axs[0].axis('off')
axs[1].axis('off')
plt.show()

#load the image
img=cv2.imread(img.paths[0])
mask=np.zeros_like(img)

#create a black mask with the same size as the image
height,width=img.shape[:2]
center=(eidth//2,height//2)
radius=min(center[0],center[1])

#Draw a white circle in the mask
cv2.circle(mask,center,radius,(255,255,255),-1)

#Apply the mask to the image
masked_image=cv2.bitwise_and(img,mask)

#Display the original image with the circular mask
fig,ax=plt.subplot(1,2,figsize=(10,5))
ax[0].imshow(cv2.cvtColor(img,cv2.COLOR_BGR2RGB))
ax[0].set_title('Original Image')
ax[1].imshow(cv2.cvtColor(masked_image,cv2.COLOR_BGR2RGB))
ax[1].set_title('MAsked Image')
ax[0].axis('off')
ax[1].axis('off')
plt.show()

