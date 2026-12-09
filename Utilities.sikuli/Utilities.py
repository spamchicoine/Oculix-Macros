# Imports

def safe_X(x): return (m*screen.x + x)

def safe_Y(y): return (m*screen.y + y)

def Norm_Region(x = 0, y = 0, w = 0, h = 0):

	rect = screen.getBounds()
	
	return Region( int(rect.width*x + safe_X(0)),
					int(rect.height*y + safe_Y(0)), 
					int(rect.width*w), 
					int(rect.height*h))