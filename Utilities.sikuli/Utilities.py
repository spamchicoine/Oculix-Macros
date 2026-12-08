# Imports

import os
import time

Dependancies = [ "Config",
				"Goal_Class",
				"Goto_Goal_Class",
				"Zone_Goal_Class",
				"Region_Class"]

for i in Dependancies:
	runScript(i)


# Load Images
Shared_Image_Path = r"C:\Users\Meronamsamho\Documents\Macros\Assets\Shared_Images"
#Shared_Image_Path = r"C:\Users\OEM\Documents\GitHub\Oculix-Macros\Assets\Shared_Images"
for root, dirs, files in os.walk(Shared_Image_Path):
    addImagePath(root)


Goto_NH_Triggers = ["Retry_icon",  "Open_World_Map_Icon", "Zoom_In_Icon",  "At_NH_Icon"]

oto_NH = Goto_Goal(World_Map_Target = "NH_Icon", Destination = "NH", Triggers = Goto_NH_Triggers)

Goto_GC_Triggers = ["Retry_icon", "At_GC_Icon", "Zoom_In_Icon", "World_Map_Icon"]

Goto_GC = Goto_Goal(World_Map_Target = "GC_Icon", Destination = "GC", Triggers = Goto_GC_Triggers)

Goto_HI_Triggers = ["Retry_icon",  "Open_World_Map_Icon", "Zoom_In_Icon",  "At_HI_Icon"]

Goto_HI = Goto_Goal(World_Map_Target = "HI_Icon", Destination = "HI", Triggers = Goto_HI_Triggers)

Goto_AW_Triggers = ["Retry_icon", "At_AW_Icon", "Zoom_In_Icon", "World_Map_Icon"]

Goto_AW = Goto_Goal(World_Map_Target = "AW_Icon", Destination = "AW", Triggers = Goto_AW_Triggers)


Stay_Inn_Triggers = ["Retry_icon", "Inn_Stay_Icon", "Inn_Eco_Room_icon", "OK_icon", "Refilled_Icon",
                    "Was_Learned_Icon", "Close_lvl_up", "Level_Up_Next_Icon", "Inn_Icon"]

Stay_Inn = Goal(Triggers = Stay_Inn_Triggers)


All_Triggers = {

        # Generic Triggers
        "Retry_icon" : Goal.Network_Retry,    # **kwargs using get to pass specific args to the function

        # Generic Dungeon Triggers
        "In_Dungeon_Icon" : Zone_Goal.In_Zone,
        "Map_Open_Icon" : Zone_Goal.Nav_Zone_Map,
        "Open_Chest_Icon" : lambda self: click(self.icon),
        "Yuzu_Icon" : lambda self: click(self.icon),       # Chest opener
        "Chest_Trapped_Icon" : Zone_Goal.Disarm_Chest,
        "Defend_Icon" : Zone_Goal.Enable_Auto_Battle,

        # Specific Dungeon triggers
        "Ghost_Castle_Entrance_Icon" : Zone_Goal.Zone_Menu,
        "You_Received" : Zone_Goal.Check_Received,
        "AW_B1F_Entrance" : Zone_Goal.Zone_Menu,
        
        # Generic Map Triggers
        "World_Map_Icon" : lambda self: click(self.icon),
        "Zoom_In_Icon" : Goto_Goal.Nav_World_Map,
        
        # Goto Specific Triggers
        
        "Open_World_Map_Icon" : lambda self: click(self.icon),
        "At_GC_Icon" : lambda self: Goto_Goal.At_Location(self, "GC"),
        "At_AW_Icon" :  lambda self: Goto_Goal.At_Location(self, "AW"),
        "At_HI_Icon" : lambda self: Goto_Goal.At_Location(self, "HI"),
        "At_NH_Icon" : lambda self: Goto_Goal.At_Location(self, "NH"),
        
        
        # Inn Specific Triggers
        "Inn_Icon" : Goal.At_Inn,
        "Inn_Stay_Icon" : Goal.Inn_Menu,
        "Inn_Eco_Room_icon" : lambda self: click(self.icon),
        "OK_icon" : lambda self: click(self.icon),
        "Refilled_Icon" : Goal.Staying_Inn,
        "Was_Learned_Icon" : lambda self: click(self.icon),
        "Close_lvl_up" : lambda self: click(self.icon),
        "Level_Up_Next_Icon" : lambda self: click(self.icon)}


