# Imports

def Safe_X(x): return (m*screen.x + x)

def Safe_Y(y): return (m*screen.y + y)

def Norm_X(x): return int(screen.getBounds().width*x + Safe_X(0))

def Norm_Y(y): return int(screen.getBounds().height*y + Safe_Y(0))

def Norm_Region(x = 0, y = 0, w = 0, h = 0):

	rect = screen.getBounds()
	
	return Region( int(rect.width*x + Safe_X(0)),
					int(rect.height*y + Safe_Y(0)), 
					int(rect.width*w), 
					int(rect.height*h))

def Safe_Exists(icon):
	#TODO
	return