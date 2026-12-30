import os
import time

# Globals
screen = Screen(1)
m = True
Highlights = False

Chest_Opener = "MC_Name"
Disarm_Attempts = 2

Action_List = [0, 2]
d = 10

Region_Similarity = 0.85

runScript("Load_Dependancies")

# Load Images
Shared_Image_Path = r"C:\Users\Meronamsamho\Documents\Macros\Assets\Shared_Images"
#Shared_Image_Path = r"C:\Users\OEM\Documents\GitHub\Oculix-Macros\Assets\Shared_Images"
for root, dirs, files in os.walk(Shared_Image_Path):
	addImagePath(root)