Alabaster_B1F_Triggers = ["Retry_icon", "In_Dungeon_Icon", "Map_Open_Icon", "Open_Chest_Icon",
                          "Yuzu_Icon", "Chest_Trapped_Icon", "AW_B1F_Entrance",
                          "Defend_Icon"]

Alabaster_B1F_Regions = [
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_0", Park_Offsets = [-110, -110]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_1", Park_Offsets = [35, 15]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_2", Park_Offsets = [0, -70]),
    #Zone_Region(Region_Icon = "Alabaster_B1F_Region_3", Park_Offsets = [5, 105]),
    #Zone_Region(Region_Icon = "Alabaster_B1F_Region_4", Park_Offsets = [-20, -20]),
    #Zone_Region(Region_Icon = "Alabaster_B1F_Region_5", Park_Offsets = [10, 0]),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_6", Park_Offsets = [20, 0])]

Alabaster_B1F = Zone_Goal(Triggers = Alabaster_B1F_Triggers, Regions = Alabaster_B1F_Regions)

Alabaster_B1F_Macro = [Alabaster_B1F]*2 + [Goto_HI, Stay_Inn, Goto_AW]

while True:
    for goal in Alabaster_B1F_Macro:
        goal.Loop()