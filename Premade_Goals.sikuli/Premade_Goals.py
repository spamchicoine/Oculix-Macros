# Triggers that are always checked
Global_Triggers = [Network_Retry, To_Title, To_Title_2, At_Title, 
                    Rise_Again, At_Disclaimer, Announcement,
                    Start_Download, To_Store, Steam_Library,
                    Pause, Reversal_Death, Wizardry_Play,
                    Wizardry_Library]

# Premade Goals Trigger Lists

Goto_NH_Triggers = [Open_World_Map, World_Map, Zoom_In, At_NH, At_GC]

Goto_GC_Triggers = [Open_World_Map, World_Map, Zoom_In, At_NH, At_GC]

Goto_HI_Triggers = [Open_World_Map, World_Map, Zoom_In, At_HI]

Goto_AW_Triggers = [Open_World_Map, World_Map, Zoom_In, At_AW]

Goto_A1_Triggers = [EoT, A1, At_A1]

Return_A1_Triggers = [Back, RtT, At_RCL]

Stay_Inn_Triggers = [Inn_Stay, Inn_Eco_Room, OK, Refilled, Was_Learned, Close_lvl_up,
                    Level_Up_Next, Inn]

Reset_Bounty_Triggers = [Adv_Guild, Adv_Guild_Request, Adv_Guild_Bounty_Reset,
                            Adv_Guild_Bounty_Wheel]

Collect_Bounty_Triggers = [Adv_Guild, Adv_Guild_Request, Completion_Report, Completion_Rewards]


# Premade Goals

Goto_NH = Goto_Goal(Target = "NH_Icon", Destination = "NH", Triggers = Goto_NH_Triggers)

Goto_GC = Goto_Goal(Target = "GC_Icon", Destination = "GC", Triggers = Goto_GC_Triggers)

Goto_HI = Goto_Goal(Target = "HI_Icon", Destination = "HI", Triggers = Goto_HI_Triggers)

Goto_AW = Goto_Goal(Target = "AW_Icon", Destination = "AW", Triggers = Goto_AW_Triggers)

Goto_A1 = Goto_Goal(Target = "A1_Icon", Destination = "A1", Triggers = Goto_A1_Triggers)

Return_A1 = Goto_Goal(Target = "RCL_Icon", Destination = "RCL", Triggers = Return_A1_Triggers)

Stay_Inn = Goal(Triggers = Stay_Inn_Triggers)

Reset_Bounty = Goal(Triggers = Reset_Bounty_Triggers)

Collect_Bounty = Goal(Triggers = Collect_Bounty_Triggers)