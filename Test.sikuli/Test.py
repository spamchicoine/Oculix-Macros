import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5

screen.exists("Start_Download_Icon"+".png",1).highlight(1)

lol = Norm_Region(0.43, 0.57, 0.15, 0.1)
#lol = Location(Norm_X(0.5), Norm_Y(0.94))
lol.highlight(1)

i_t = time.time()

while False:
	Stay_Inn.Loop()