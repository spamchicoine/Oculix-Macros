# Generic Triggers
Network_Retry = Trigger(icon = "Retry_icon", func = lambda self: click(self.icon), area = Norm_Region(0.3, 0.5, 0.4, 0.2))
Pause = Trigger(icon = "Pause_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.3, 0.5, 0.4, 0.2))
To_Title = Trigger(icon = "To_Title_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.3, 0.5, 0.4, 0.2))
To_Title_2 = Trigger(icon = "To_Title_2_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.3, 0.5, 0.4, 0.2))
At_Title = Trigger(icon = "At_Title_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.45, 0.3, 0.1, 0.15))
To_Store = Trigger(icon = "To_Store", func = lambda self: click(self.icon), area = Norm_Region(0.3, 0.5, 0.4, 0.2))
Steam_Library = Trigger(icon = "Steam_Library_Icon", func = lambda self: click(self.icon), area = Norm_Region(0, 0, 0.25, 0.5))
Wizardry_Library = Trigger(icon = "Wizardry_Library_Icon", func = lambda self: click(self.icon), area = Norm_Region(0, 0, 0.25, 0.5))
Wizardry_Play = Trigger(icon = "Play_Icon", func = lambda self: click(self.icon), area = Norm_Region(0, 0, 0.5, 0.5))
At_Disclaimer = Trigger(icon = "At_Disclaimer_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.35, 0.35, 0.3, 0.23))
Start_Download = Trigger(icon = "Start_Download_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.43, 0.57, 0.15, 0.1))
Announcement = Trigger(icon = "Announcement_Icon", func = lambda self: click(Location(Norm_X(0.5), Norm_Y(0.94))), area = Norm_Region(0.45, 0.11, 0.1, 0.05))
Rise_Again = Trigger(icon = "Rise_Again_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.45, 0.47, 0.1, 0.05))

Reversal_Death = Trigger(icon = "Reversal_Death_Icon", func = Goal.Reversal_Death, area =  Norm_Region(0.44, 0.03, 0.1, 0.1))

# Generic Zone Triggers
In_Dungeon = Trigger(icon = "In_Dungeon_Icon", func = Zone_Goal.In_Zone, area = Norm_Region(0.90, 0.22, 0.1, 0.05))
Map_Open = Trigger(icon = "Map_Open_Icon", func = Zone_Goal.Nav_Zone_Map, area = Norm_Region(0.45, 0.87, 0.1, 0.1))
Open_Chest = Trigger(icon = "Open_Chest_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.4, 0.77, 0.2, 0.1))
Chest_Opener = Trigger(icon = Chest_Opener, func = lambda self: click(self.icon), area = Norm_Region(0.35, 0.65, 0.3, 0.3))                 # Chest opener
Chest_Trapped = Trigger(icon = "Chest_Trapped_Icon", func = Zone_Goal.Disarm_Chest, area = Norm_Region(0.32, 0.1, 0.1, 0.1))
Defend = Trigger(icon = "Defend_Icon", func = Zone_Goal.Enable_Auto_Battle, area = Norm_Region(0.47, 0.72, 0.1, 0.1))
Harken = Trigger(icon = "Return_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.47, 0.76, 0.06, 0.05))

# Specific Zone triggers
Ghost_Castle_Entrance = Trigger(icon = "GC_Entrance_Icon", func = Zone_Goal.Zone_Menu, area = Norm_Region(0.52, 0.27, 0.1, 0.06))
Keep_1F = Trigger(icon = "Keep_1F_Icon", func = Zone_Goal.Zone_Menu, area = Norm_Region(0.5, 0.47, 0.15, 0.1))
Keep_2F = Trigger(icon = "Keep_2F_Icon", func = Zone_Goal.Zone_Menu, area = Norm_Region(0.54, 0.44, 0.1, 0.05))

You_Received = Trigger(icon = "You_Received", func = Zone_Goal.Check_Received, area = Norm_Region(0.35, 0.45, 0.2, 0.1))

AW_B1F_Entrance = Trigger(icon = "AW_B1F_Entrance", func = Zone_Goal.Zone_Menu, area = Norm_Region(0.5, 0.45, 0.15, 0.15))
B7F = Trigger(icon = "B7F_Icon", func = Zone_Goal.Zone_Menu, area = Norm_Region(0.51, 0.49, 0.13, 0.06))

# Generic Goto Triggers
World_Map = Trigger(icon = "World_Map_Icon", func = Goto_Goal.Open_Nav, area = Norm_Region(0.57, 0.9, 0.1, 0.1))
Open_World_Map = Trigger(icon = "Open_World_Map_Icon", func = Goto_Goal.Open_Nav, area = Norm_Region(0.45, 0.6, 0.25, 0.1))
Zoom_In = Trigger(icon = "Zoom_In_Icon", func = Goto_Goal.Nav_World_Map, area = Norm_Region(0.84, 0.76, 0.1, 0.1))

# Specific Location Triggers
At_GC = Trigger(icon = "At_GC_Icon", func = lambda self: Goto_Goal.At_Location(self, "GC"), area = Norm_Region(0.35, 0.04, 0.3, 0.15))
At_AW = Trigger(icon = "At_AW_Icon", func = lambda self: Goto_Goal.At_Location(self, "AW"), area = Norm_Region(0.35, 0.04, 0.3, 0.15))
At_HI = Trigger(icon = "At_HI_Icon", func = lambda self: Goto_Goal.At_Location(self, "HI"), area = Norm_Region(0.4, 0.55, 0.1, 0.15))
At_NH = Trigger(icon = "At_NH_Icon", func = lambda self: Goto_Goal.At_Location(self, "NH"), area = Norm_Region(0.34, 0.45, 0.1, 0.15))
At_RCL = Trigger(icon = "At_RCL_Icon", func = lambda self: Goto_Goal.At_Location(self, "RCL"), area = Norm_Region(0.64, 0.71, 0.08, 0.09))
At_A1 = Trigger(icon = "B7F_Icon", func = lambda self: Goto_Goal.At_Location(self, "A1"), area = Norm_Region(0.51, 0.49, 0.13, 0.06))

EoT = Trigger(icon = "Edge_of_Town_Icon", func = Goto_Goal.Open_Nav, area = Norm_Region(0.59, 0.51, 0.06, 0.09))
A1 = Trigger(icon = "A1_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.51, 0.49, 0.13, 0.06))
RtT = Trigger(icon = "Return_to_Town_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.52, 0.62, 0.11, 0.05))
Back = Trigger(icon = "Back_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.52, 0.62, 0.11, 0.05))

# Inn Specific Triggers
Inn = Trigger(icon = "Inn_Icon", func = Goal.At_Inn, area = Norm_Region(0.25, 0.25, 0.5, 0.5))
Inn_Stay = Trigger(icon = "Inn_Stay_Icon", func = Goal.Inn_Menu, area = Norm_Region(0.48, 0.43, 0.25, 0.1))
Inn_Eco_Room = Trigger(icon = "Inn_Eco_Room_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.48, 0.4, 0.15, 0.25))
OK = Trigger(icon = "OK_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.5, 0.6, 0.1, 0.1))
Refilled = Trigger(icon = "Refilled_Icon", func = Goal.Staying_Inn, area = Norm_Region(0.35, 0.4, 0.3, 0.3))
Was_Learned = Trigger(icon = "Was_Learned_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.43, 0.61, 0.1, 0.25))
Close_lvl_up = Trigger(icon = "Close_lvl_up", func = lambda self: click(self.icon), area = Norm_Region(0.04, 0.9, 0.1, 0.1))
Level_Up_Next = Trigger(icon = "Level_Up_Next_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.04, 0.9, 0.1, 0.1))

# Adventurer's Guild Triggers
Adv_Guild = Trigger(icon = "Adv_Guild_Icon", func = Goal.At_Adv_Guild, area = Norm_Region(0.25, 0.25, 0.5, 0.5))
Adv_Guild_Request = Trigger(icon = "Adv_Guild_Request_Icon", func = Goal.Adv_Menu, area = Norm_Region(0.51, 0.15, 0.2, 0.1))
#Adv_Guild_Request_Tabs = Trigger(icon = "Adv_Guild_Grade_Exam_Tab_Icon", func = Goal.Adv_Request_Tabs, area = Norm_Region(0.25, 0.25, 0.5, 0.5))    # Not needed as if we select the bounty tab it will save
Adv_Guild_Bounty_Reset = Trigger(icon = "Bounty_Reset_Icon", func = Goal.Bounty_List, area = Norm_Region(0.6, 0.95, 0.05, 0.05))
Adv_Guild_Bounty_Wheel = Trigger(icon = "Bounty_Select_All_Icon", func = Goal.Bounty_Wheel, area = Norm_Region(0.49, 0.79, 0.1, 0.07))

Completion_Report = Trigger(icon = "Completion_Report_Icon", func = lambda self: click(self.icon), area = Norm_Region(0.36, 0.20, 0.15, 0.05))
Completion_Rewards = Trigger(icon = "Rewards_Earned_Icon", func = Goal.Completed_Bounty,  area = Norm_Region(0.36, 0.20, 0.15, 0.05))


