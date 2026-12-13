# Triggers that are always checked
Global_Triggers = [Network_Retry, To_Title, At_Title,
                    At_Disclaimer, Announcement, Start_Download]

# Premade Goals Trigger Lists

Goto_NH_Triggers = [Open_World_Map, Zoom_In, At_NH]

Goto_GC_Triggers = [At_GC, Zoom_In, World_Map]

Goto_HI_Triggers = [Open_World_Map, Zoom_In, At_HI]

Goto_AW_Triggers = [At_AW, Zoom_In, World_Map]

Goto_Abyss_1_Triggers = []

Stay_Inn_Triggers = [Inn_Stay, Inn_Eco_Room, OK, Refilled, Was_Learned, Close_lvl_up,
                    Level_Up_Next, Inn]

Reset_Bounty_Trigger_List = [Adv_Guild, Adv_Guild_Request, Adv_Guild_Bounty_Reset,
                            Adv_Guild_Bounty_Wheel]


# Premade Goals

Goto_NH = Goto_Goal(World_Map_Target = "NH_Icon", Destination = "NH", Triggers = Goto_NH_Triggers)

Goto_GC = Goto_Goal(World_Map_Target = "GC_Icon", Destination = "GC", Triggers = Goto_GC_Triggers)

Goto_HI = Goto_Goal(World_Map_Target = "HI_Icon", Destination = "HI", Triggers = Goto_HI_Triggers)

Goto_AW = Goto_Goal(World_Map_Target = "AW_Icon", Destination = "AW", Triggers = Goto_AW_Triggers)

Stay_Inn = Goal(Triggers = Stay_Inn_Triggers)

Reset_Bounty = Goal(Triggers =Reset_Bounty_Trigger_List)