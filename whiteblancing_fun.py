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
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        card = gray[cord1:cord2, cord3:cord4]

        ret, thresh = cv2.threshold(card, lower, 255, cv2.THRESH_BINARY)
    
        cnts = cv2.findContours(thresh, mode=cv2.RETR_LIST, method=cv2.CHAIN_APPROX_NONE)
        cnts = imutils.grab_contours(cnts)
        cnts = sorted(cnts, key=cv2.contourArea, reverse=True)[:1]
        for i, cnt in enumerate(cnts): area = cv2.contourArea(cnt)
        
        cnt = np.array(cnts)
        lower -= 8
    
    #### Finding the pixel value to white balance each layer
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
 

    return img8

