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

def Safe_Exists(icon, t=0, area = screen):
    jcon = area.exists(icon+".png", t)
    if (jcon != None) and (jcon.getScore() <= 1.0):
        return jcon

    return None

def Get_Norm_Region(icon):
    screen_w = float(screen.getBounds().width)
    screen_h = float(screen.getBounds().height)
    
    x = icon.getRect().x - Safe_X(0)
    y = icon.getRect().y - Safe_Y(0)

    return (x / screen_w,
            y / screen_h, 
            icon.getRect().width / screen_w, 
            icon.getRect().height / screen_h)