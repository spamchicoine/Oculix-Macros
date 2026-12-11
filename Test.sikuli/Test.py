import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5

screen.exists("NH_Icon"+".png",1).highlight(1)

lol = Norm_Region(0.48, 0.4, 0.15, 0.25)
#lol = Location(Norm_X(0.5), Norm_Y(0.94))
lol.highlight(1)

i_t = time.time()

while False:
	Stay_Inn.Loop()