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


def Whitebalance(imgname, card_loc):
    
    cord1, cord2, cord3, cord4 = card_loc

    print("\n","working on: ", imgname)
    
    name = imgname
    lower = 225
    area = 0
    
    while area < 60000: 
        img = cv2.imread(os.path.abspath(imgname))
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) ## greyscale
        card = gray[cord1:cord2, cord3:cord4]

        ### apply binary thresholding
        ret, thresh = cv2.threshold(card, lower, 255, cv2.THRESH_BINARY) # 225 so that it recognisesonly the white block
    
        cnts = cv2.findContours(thresh, mode=cv2.RETR_LIST, method=cv2.CHAIN_APPROX_NONE)
        cnts = imutils.grab_contours(cnts)
        cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:1]
        for i, cnt in enumerate(cnts): area = cv2.contourArea(cnt)
        
        # cv2.drawContours(image=gray, contours=cnts, color=(50, 255, 100), contourIdx=-1, thickness=10, lineType=cv2.LINE_AA)
        # plt.imshow(gray); plt.show()  ## comment out if you want to see the white box it has found
        
        cnt = np.array(cnts)
        lower -= 8
    
    #### Finding the value to white balance each layer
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

    v0 = round(242/int(np.average(WHITE_BOX[:,:,0])),4) #eg: 1.0759
    v1 = round(243/int(np.average(WHITE_BOX[:,:,1])),4)
    v2 = round(243/int(np.average(WHITE_BOX[:,:,2])),4)
            
    (B, G, R) = cv2.split(img)
    
    B_l_fun = lambda ele: ele * v0 
    G_l_fun = lambda ele: ele * v1
    R_l_fun = lambda ele: ele * v2
    clamp = lambda ele:np.clip(ele, 0, 255)
    
    B = B_l_fun(B)  ## multiply v0 to first layer of the image 
    G = G_l_fun(G)  ## multiply v1 to second layer of the image
    R = R_l_fun(R)  ## multiply v2 to third layer of the image
        
    merged = cv2.merge([B, G, R])
    merged = clamp(merged)

    img8 = merged.astype('uint8')
 
    ####
    # Change dir before saving
    # name = re.findall(r"Lep_\d\d\d\d\d\d",img_path)
    # name_str = str(name[0])
    # cv2.imwrite("%s_Wbalanced.png"%(name_str), merged)
    # cv2.imwrite(os.path.join(new_folder, name), img8)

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