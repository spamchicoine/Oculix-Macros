Baileys_Triggers = [ Ghost_Castle_Entrance, You_Received,
                    In_Dungeon, Map_Open, Open_Chest,
                    Chest_Opener, Chest_Trapped, Defend]

Baileys_Regions = [
    Zone_Region(Region_Icon = "Baileys_Region_0", Park_Offsets = [-20, 50], Ore_Deposits = "Baileys_Ore_Deposit_0", Ore_Offsets = [90, 50], Ore_Socket = "Ore_Socket_Baileys"),
    Zone_Region(Region_Icon = "Baileys_Region_1", Park_Offsets = [0, 30]),
    Zone_Region(Region_Icon = "Baileys_Region_2", Park_Offsets = [-35, -20], Ore_Deposits = "Baileys_Ore_Deposit_1", Ore_Offsets = [-145, 90], Ore_Socket = "Ore_Socket_Baileys"),
    Zone_Region(Region_Icon = "Baileys_Region_3", Park_Offsets = [35, -20], Ore_Deposits = "Baileys_Ore_Deposit_1", Ore_Offsets = [70, 90], Ore_Socket = "Ore_Socket_Baileys"),
    Zone_Region(Region_Icon = "Baileys_Region_4", Park_Offsets = [0, 0])]

Clear_Baileys = Zone_Goal(Triggers = Baileys_Triggers, Regions = Baileys_Regions)

Baileys_Macro = [Clear_Baileys]*3 + [Goto_NH, Stay_Inn, Goto_GC]

#Clear_Baileys.Goto_Ore_Deposit()

while True:
    for goal in Baileys_Macro:
        goal.Loop()