import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5

reggy = screen

icon = reggy.exists("Alabaster_B1F_Region_4", 0)
icon.highlight(1)

Offset = [-15, -90]
screen.click(Location(icon.getCenter().x + Offset[0], icon.getCenter().y + Offset[1]))

#Norm_Coords = Get_Norm_Region(icon)

#print(Norm_Coords)

#Test = Norm_Region(0.5, 0.93, 0.1, 0.06)
#Test.highlight(1)

while False:
    Return_A1.Loop()