import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5

reggy = screen

icon = reggy.exists("Ore_Socket_Keep_2F_2", 0)
icon.highlight(1)

Offset = [110, -90]
screen.click(Location(icon.getCenter().x + Offset[0], icon.getCenter().y + Offset[1]))

#Norm_Coords = Get_Norm_Region(icon)

#print(Norm_Coords)

#Test = Norm_Region(0.36, 0.20, 0.15, 0.05)
#Test.highlight(1)

while False:
    Return_A1.Loop()