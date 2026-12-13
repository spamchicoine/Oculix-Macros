import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5

icon = screen.exists("B7F_Icon", 0)
icon.highlight(1)

#Ore_Offset = [-145, 90]
#screen.click(Location(icon.getCenter().x + Ore_Offset[0], icon.getCenter().y + Ore_Offset[1]))

print(Get_Norm_Region(icon))

lol = Norm_Region(0.51, 0.49, 0.13, 0.06)

#lol = Location(Norm_X(0.5), Norm_Y(0.94))
lol.highlight(1)

while False:
    Reset_Bounty.Loop()