import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5


#icon = Norm_Region(0.35, 0.95, 0.1, 0.05).exists("Bounty_List_Exit_Icon", 0)
#icon.highlight(1)

#Park_Offset = [0, 50]

#screen.click(Location(icon.getCenter().x + Park_Offset[0], icon.getCenter().y + Park_Offset[1]))

#lol = Norm_Region(0.49, 0.79, 0.1, 0.07)
#lol = Location(Norm_X(0.5), Norm_Y(0.94))
#lol.highlight(1)

i_t = time.time()

while True:
	Reset_Bounty.Loop()