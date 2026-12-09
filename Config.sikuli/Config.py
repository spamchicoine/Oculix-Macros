import os
import time

# Globals
screen = Screen(0)
m = False

Set_Sheli = False
Sheli_Order = 2
d = 10
Stop_Distance = 0

runScript("Load_Dependancies")

# Load Images
Shared_Image_Path = r"C:\Users\Meronamsamho\Documents\Macros\Assets\Shared_Images"
#Shared_Image_Path = r"C:\Users\OEM\Documents\GitHub\Oculix-Macros\Assets\Shared_Images"
for root, dirs, files in os.walk(Shared_Image_Path):
	addImagePath(root)