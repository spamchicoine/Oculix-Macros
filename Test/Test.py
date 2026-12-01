
#from Utilities.Utilities import *



Regions = ["Region_0", "Region_1", "Region_2", "Region_3", "Region_4"]

Region_Offset = [[-20, 50], [0, 30], [-35, -20], [35, -20], [0, 0]]

Ore_Deposits  = ["Ore_Deposit_0", None, "Ore_Deposit_1", "Ore_Deposit_1", None]

Ore_Offset = [[200, 160], None, [60, 200], [275, 205], None]    #Offset from corner of Region to ore location

Objectives = ["Stay_Inn", "GOTO_Ghost_Castle", "GOTO_Northern_Hollow", "Clearing_Dungeon"]    #Possible States
Objective = Objectives[0] # Starting state

State_Completed = {"NH": False, "GC": False}

In_Location = {"NH": False, "GC": False}

Targets = {"NH": "Northern_Hollow_Icon"}

GOTO_NH_Triggers = ["Retry_icon"]


def GOTO(Location):
    global Targets
    global State_Completed

    print("Going to", Location)

    State_Loop(Location)


def State_Loop(Location):

    
    
    State_Completed[Location] = False

    while not State_Completed[Location]:    # Iterate over possible scenarios and respond accordingly with the respective function
        
        for trig, (func, args) in items:
            #Settings.MinSimilarity = 0.8
            icon = s.exists(trig+".png",0)

            if icon != None:    # Check if scenario is present
                icon.highlight(1)
                print("Found",trig)
                func(*args(jcon=icon, location = Location))     # *args passes in an abritrary number of arguments to abritrary functions
                
    return

def At_Location(Location):
    print("In", Location)
    global In_Location

    In_Location[Location] = True
    return

def Network_Retry(**kwargs):
    print("retrying network connection")
    return

def In_Dungeon(**Kwargs):
    print("In Dungeon")
    return

def Nav_Map(**kwargs):
    print("Navigating Map")
    return

def click(**kwargs):
    print("click")
    return

Triggers = {

        # Generic triggers
        "Retry_icon" : Network_Retry,    # **kwargs using get to pass specific args to the function

        # Generic Dungeon triggers
        "In_Dungeon_Icon" : In_Dungeon,
        "Map_Open_Icon" : Nav_Map,
        "Open_Chest_Icon" : click,
        "Yuzu_Icon" : click,        # Chest opener
        "Chest_Trapped_Icon" : Disarm_Chest,
        "Defend_Icon": Auto_Battle,

        # Ghost castle specific
        "Ghost_Castle_Entrance_Icon": (Dungeon_Entrance, lambda **kwargs: (kwargs.get("jcon"),)),
        "You_Received": (Check_Recieved, lambda **kwargs: (kwargs.get("jcon"),)),

        # Generic map triggers
        "Open_World_Map_Icon": (Open_World_Map, lambda **kwargs: (kwargs.get("jcon"),)),
        "Zoom_In_Icon": (GOTO_World_Map_Target, lambda **kwargs: (kwargs.get("target"),)),
        "World_Map_icon": (Open_World_Map, lambda **kwargs: (kwargs.get("jcon"),)),

        # Generic location triggers
        "Inn_Icon": (At_Inn, lambda **kwargs: (kwargs.get("jcon"),)),
        "Inn_Stay_Icon": (Inn_Menu, lambda **kwargs: (kwargs.get("jcon"),)),
        "Inn_Eco_Room_icon": (click, lambda **kwargs: (kwargs.get("jcon"),)),
        "OK_icon": (click, lambda **kwargs: (kwargs.get("jcon"),)),
        "Refilled_Icon": (Staying_Inn, lambda **kwargs: (kwargs.get("jcon"),)),
        "Was_Learned_Icon": (click, lambda **kwargs: (kwargs.get("jcon"),)),
        "Close_lvl_up": (click, lambda **kwargs: (kwargs.get("jcon"),)),
        "Level_Up_Next_Icon": (click, lambda **kwargs: (kwargs.get("jcon"),))}



flag = False
while flag:
    if State == Objectives[0]:    # Stay at inn
        GOTO_Stay_Inn()
        State = Objective[1]
        
    elif State == Objectives[1]:    # GOTO Ghost Castle
        GOTO_GC()
        State = Objective[3]

    elif State == Objectives[2]:    # GOTO Northern Hollow
        GOTO_NH()
        State = Objective[0]
        
    elif State == Objectives[3]:    # Clearing dungeon
        for i in range(3):
            Clear_Dungeon()
        
        State = Objective[2]

    else:
        print("State not found")
        break