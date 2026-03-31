from whiteblancing_fun import Whitebalance
import os
import cv2

# --------------------------------
input_folder_path = '/home/test_wb/'   ## CHANGE
output_folder_path = '/home/test_wb_out/' ## CHANGE

valid_suffix = (".jpg", ".jpeg", ".tif", ".tiff", ".JPG")

card_loc = [0, -1, 0, 1100]   ### [cord1:cord2, cord3:cord4] Color card location

# --------------------------------

os.chdir(input_folder_path)

for imgg in os.listdir():
    name = imgg
    if name.lower().endswith(valid_suffix): img_w = Whitebalance(imgg,card_loc, show=True)
        
    save_name = output_folder_path + "/%s"%(name)
    cv2.imwrite(save_name, img_w)  ## saves the image
    