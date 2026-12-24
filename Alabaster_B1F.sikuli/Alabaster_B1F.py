Alabaster_B1F_Triggers = [In_Dungeon, Map_Open, Open_Chest,
                          Chest_Opener, Chest_Trapped, AW_B1F_Entrance,
                          Defend]

Alabaster_B1F_Regions = [
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_0", Park_Offsets = [-110, -75]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_1", Park_Offsets = [-145, 35]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_2", Park_Offsets = [-55, -90]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_3", Park_Offsets = [-20, 120]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_4", Park_Offsets = [-15, -90]),
    #Zone_Region(Region_Icon = "Alabaster_B1F_Region_5", Park_Offsets = [10, 0]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_6", Park_Offsets = [20, 0])]

Alabaster_B1F = Zone_Goal(Triggers = Alabaster_B1F_Triggers, Regions = Alabaster_B1F_Regions)
 
Alabaster_B1F_Macro = [Goto_AW] + [Alabaster_B1F]*2 + [Goto_HI, Stay_Inn]

while True:
    for goal in Alabaster_B1F_Macro:
        goal.Loop()