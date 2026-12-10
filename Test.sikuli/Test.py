import time

Settings.WaitScanRate = 3
Settings.MinSimilarity = 0.7
Settings.MoveMouseDelay = 0.5

screen.exists("At_Title_Icon"+".png",1).highlight(1)

lol = Norm_Region(0.45, 0.3, 0.1, 0.15)
lol.highlight(1)

i_t = time.time()

while False:
	Stay_Inn.Loop()