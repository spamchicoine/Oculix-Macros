import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5

#screen.exists("Open_World_Map_Icon"+".png",1).highlight(1)

lol = Norm_Region(0.23, 0.1, 0.53, 0.8)
lol.highlight(1)

i_t = time.time()

while False:
	Stay_Inn.Loop()