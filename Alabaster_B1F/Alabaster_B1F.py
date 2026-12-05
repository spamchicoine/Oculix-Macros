Alabaster_B1F_Triggers = ["Retry_icon", "In_Dungeon_Icon", "Map_Open_Icon", "Open_Chest_Icon",
                          "Yuzu_Icon", "Chest_Trapped_Icon", "AW_B1F_Entrance",
                          "Defend_Icon"]

Alabaster_B1F_Regions = [
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_0", Region_Offsets = [35, -130], Ore_Deposits = None, Ore_Offsets = None),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_1", Region_Offsets = [-15, -40], Ore_Deposits = None, Ore_Offsets = None),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_2", Region_Offsets = [35, -50], Ore_Deposits = None, Ore_Offsets = None),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_3", Region_Offsets = [5, 105], Ore_Deposits = None, Ore_Offsets = None),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_4", Region_Offsets = [-20, -20], Ore_Deposits = None, Ore_Offsets = None),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_5", Region_Offsets = [10, 0], Ore_Deposits = None, Ore_Offsets = None),
    Zone_Region(Region_Icon = "Alabaster_B1F_Region_6", Region_Offsets = [20, 0], Ore_Deposits = None, Ore_Offsets = None)]

Alabaster_B1F = Zone_Goal(Triggers = Alabaster_B1F_Triggers, Regions = Alabaster_B1F_Regions)

Alabaster_B1F_Macro = [Alabaster_B1F, Goto_HI, Stay_Inn, Goto_AW]

Settings.MinSimilarity = 0.7
s.exists("Auto_Move.png", 5).highlight(1)

while False:
    for goal in Alabaster_B1F_Macro:
        goal.Loop()