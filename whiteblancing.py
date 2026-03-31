#################  whitebalancing function ######################

import os 
import cv2
from PIL import Image
import numpy as np
import matplotlib.pyplot as plt


import matplotlib.image as img
import re
import imutils
from tqdm import tqdm
from IPython.display import clear_output


def Whitebalance(imgname, card_loc,show):
    
    cord1, cord2, cord3, cord4 = card_loc

    print("\n","working on: ", imgname)
    
    name = imgname
    lower = 225
    area = 0
    
    while area < 60000: 
        img = cv2.imread(os.path.abspath(imgname))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 
        card = gray[cord1:cord2, cord3:cord4]

        ret, thresh = cv2.threshold(card, lower, 255, cv2.THRESH_BINARY)
    
        cnts = cv2.findContours(thresh, mode=cv2.RETR_LIST, method=cv2.CHAIN_APPROX_NONE)
        cnts = imutils.grab_contours(cnts)
        cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:1]
        for i, cnt in enumerate(cnts): area = cv2.contourArea(cnt)
        
        cnt = np.array(cnts)
        lower -= 8
    

    for c in cnts:
        x,y,w,h = cv2.boundingRect(c) 
        
    h=int(h/2)+2
    y=int(y+h)
    h=5
    
    w=int(w/2)-2
    x=int(w+x)
    w=5
    
    card = cv2.imread(os.path.abspath(imgname))[cord1:cord2, cord3:cord4]
    WHITE_BOX = card[y:y+h, x:x+w] 

    v0 = round(242/int(np.average(WHITE_BOX[:,:,0])),4)
    v1 = round(243/int(np.average(WHITE_BOX[:,:,1])),4)
    v2 = round(243/int(np.average(WHITE_BOX[:,:,2])),4)
            
    (B, G, R) = cv2.split(img)
    
    B_l_fun = lambda ele: ele * v0 
    G_l_fun = lambda ele: ele * v1
    R_l_fun = lambda ele: ele * v2
    clamp = lambda ele:np.clip(ele, 0, 255)
    
    B = B_l_fun(B)  
    G = G_l_fun(G)  
    R = R_l_fun(R)  
    
    merged = cv2.merge([B, G, R])
    merged = clamp(merged)

    img8 = merged.astype('uint8')

    if show:
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        img8_rgb = cv2.cvtColor(img8, cv2.COLOR_BGR2RGB)

        plt.figure(figsize=(10, 5))

        plt.subplot(1, 2, 1)
        plt.imshow(img_rgb)
        plt.title("Original")
        plt.axis("off")

        plt.subplot(1, 2, 2)
        plt.imshow(img8_rgb)
        plt.title("White Balanced")
        plt.axis("off")

        plt.tight_layout()
        plt.show()


    return img8



# --------------------------------
input_folder_path = '/home/sbhansali/test_wb'   ## CHANGE
output_folder_path = '/home/sbhansali/test_wb_out' ## CHANGE

valid_suffix = ("_dorsal.jpg", "_dorsal.jpeg", "_dorsal.tif", "_dorsal.tiff", "_dorsal.JPG")

card_loc = [0, -1, 0, 1100]   ### For colour card placed on the left margin of the image

# --------------------------------

os.chdir(input_folder_path)

for imgg in os.listdir():
    name = imgg
    if name.lower().endswith(valid_suffix): img_w = Whitebalance(imgg)
        
    save_name = output_folder_path + "/%s"%(name) ## the full path with name of the output image
    cv2.imwrite(save_name, img_w)  ## saves the image