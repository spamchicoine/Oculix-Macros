Baileys_Triggers = ["Retry_icon", "In_Dungeon_Icon", "Map_Open_Icon", "Open_Chest_Icon",
                          "Yuzu_Icon", "Chest_Trapped_Icon", "Ghost_Castle_Entrance_Icon", "You_Received",
                          "Defend_Icon"]

Baileys_Regions = [
    Zone_Region(Region_Icon = "Baileys_Region_0", Region_Offsets = [-20, 50], Ore_Deposits = "Baileys_Ore_Deposit_0", Ore_Offsets = [200, 160]),
    Zone_Region(Region_Icon = "Baileys_Region_1", Region_Offsets = [0, 30], Ore_Deposits = None, Ore_Offsets = None),
    Zone_Region(Region_Icon = "Baileys_Region_2", Region_Offsets = [-35, -20], Ore_Deposits = "Baileys_Ore_Deposit_1", Ore_Offsets = [60, 200]),
    Zone_Region(Region_Icon = "Baileys_Region_3", Region_Offsets = [35, -20], Ore_Deposits = "Baileys_Ore_Deposit_1", Ore_Offsets = [275, 205]),
    Zone_Region(Region_Icon = "Baileys_Region_4", Region_Offsets = [0, 0], Ore_Deposits = None, Ore_Offsets = None)
]

Clear_Baileys = Zone_Goal(Triggers = Baileys_Triggers, Regions = Baileys_Regions)

Baileys_Macro = [Clear_Baileys]*3 + [Goto_NH, Stay_Inn, Goto_GC]

while True:
    for goal in Baileys_Macro:
        goal.Loop()