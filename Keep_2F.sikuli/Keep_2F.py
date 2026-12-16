Keep_2F_Triggers = [Keep_2F, Harken, You_Received,
					In_Dungeon, Map_Open, Open_Chest,
					Chest_Opener, Chest_Trapped, Defend]

Keep_2F_Regions = [
    Zone_Region(Region_Icon = "Keep_2F_Region_0", Park_Offsets = [110, -90], Zone_Move = True),
    Zone_Region(Region_Icon = "Keep_2F_Region_1", Park_Offsets = [-90, -50]),
    Zone_Region(Region_Icon = "Keep_2F_Region_2", Park_Offsets = [110, 15], Ore_Deposits = "Keep_2F_Ore_Deposit_2", Ore_Offsets = [-105, 15], Ore_Socket = "Ore_Socket_Keep_2F_2"),
    Zone_Region(Region_Icon = "Keep_2F_Region_1", Park_Offsets = [55, 90], Zone_Move = True),
    Zone_Region(Region_Icon = "Keep_2F_Region_3", Park_Offsets = [145, 105]),
    Zone_Region(Region_Icon = "Keep_2F_Region_4", Park_Offsets = [-35, 125]),
    Zone_Region(Region_Icon = "Keep_2F_Region_5", Park_Offsets = [50, 55]), #Ore_Deposits = "Keep_2F_Ore_Deposit_5",s Ore_Offsets = [15, 125], Ore_Socket = "Ore_Socket_Keep_2F_4"),
    Zone_Region(Region_Icon = "Keep_2F_Region_6", Park_Offsets = [20, 0]),
    Zone_Region(Region_Icon = "Keep_2F_Region_7", Park_Offsets = [215, -20], Ore_Deposits = "Keep_2F_Ore_Deposit_5", Ore_Offsets = [180, -20], Ore_Socket = "Ore_Socket_Keep_2F_4"),
    Zone_Region(Region_Icon = "Keep_2F_Region_8", Park_Offsets = [345, -90], Zone_Move = True),
    Zone_Region(Region_Icon = "Keep_2F_Region_9", Park_Offsets = [-95, 55])]

Clear_Keep_2F = Zone_Goal(Triggers = Keep_2F_Triggers, Regions = Keep_2F_Regions)

Keep_2F_Macro = [Clear_Keep_2F, Goto_NH, Stay_Inn, Goto_GC]

while True:
    for goal in Keep_2F_Macro:
        goal.Loop()