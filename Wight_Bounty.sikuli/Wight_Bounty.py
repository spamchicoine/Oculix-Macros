Wight_Bounty_Triggers = [ B7F, In_Dungeon, Map_Open, Open_Chest,
                    Chest_Opener, Chest_Trapped, Defend, Harken]

Wight_Bounty_Regions = [
    Zone_Region(Region_Icon = "Wight_Bounty_Region_0", Park_Offsets = [-75, -55], Zone_Move = True),
    Zone_Region(Region_Icon = "Wight_Bounty_Region_1", Park_Offsets = [-20, 0]),
    Zone_Region(Region_Icon = "Wight_Bounty_Region_1", Park_Offsets = [125, 0], Zone_Move = True),
    Zone_Region(Region_Icon = "Wight_Bounty_Region_0", Park_Offsets = [35, 90])]

Wight_Bounty = Zone_Goal(Triggers = Wight_Bounty_Triggers, Regions = Wight_Bounty_Regions)

Wight_Bounty_Macro = [Reset_Bounty, Goto_A1, Wight_Bounty, Return_A1, Collect_Bounty]*3 + [Stay_Inn]

while True:
    for goal in Wight_Bounty_Macro:
        goal.Loop()