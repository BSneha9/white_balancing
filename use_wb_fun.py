from whiteblancing_fun import Whitebalance
import os
import cv2

# --------------------------------
input_folder_path = '/path/to/image/folder'   
output_folder_path = '/paht/to/save/folder'

valid_suffix = (".jpg", ".jpeg", ".tif", ".tiff", ".JPG")

card_loc = [0, -1, 0, 1100]   ### (0:-1, 0:1100) Color card coordinaets color

# --------------------------------

os.chdir(input_folder_path)

for imgg in os.listdir():
    name = imgg
    if name.lower().endswith(valid_suffix): img_w = Whitebalance(imgg)
        
    save_name = output_folder_path + "/%s"%(name) 
    cv2.imwrite(save_name, img_w)

    