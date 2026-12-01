
import time

class Goal:

    def __init__(self, Triggers):
        self.icon = None
        self.Goal_Completed = False
        self.Triggers = Triggers
        self.Stayed_Inn = False

    def Loop(self):
        self.Goal_Completed = False

        while not self.Goal_Completed:    # Iterate over possible scenarios and respond accordingly with the respective function
            self.State_Loop()

        print(self, "Goal Completed")

        return
    
    def State_Loop(self):
        
        for trig in self.Triggers:

            time.sleep(1)

            print(trig, All_Triggers[trig])

            '''Settings.MinSimilarity = 0.8
            self.icon = s.exists(trig+".png",0)

            if self.icon != None:    # Check if scenario is present
                self.icon.highlight(1)
                print("Found", trig)

                All_Triggers[trig](self)''' 
                
        return

    def Network_Retry(self):
        print("retrying network connection")
        return

    def click(self):
        print("click")
        return

    def At_Inn(self):
        

        if self.Stayed_Inn:
            print("Exited Inn")
            self.Goal_Completed = True

        else:
            print("Enter Inn")
            #self.icon.highlight(1).click()
        
        return

    def Inn_Menu(self):
        print("Inn Menu")

        if self.Stayed_Inn:
            print("Exit Inn Menu")
            '''jcon = s.exists("Inn_Exit_icon.png", 2)
            if jcon != None:
                jcon.highlight(1).click()'''
                        
        else:
            print("Staying Inn")
            self.icon.highlight(1).click()

        return

    def Staying_Inn(self):
        self.Stayed_Inn = True
        print("Staying in Inn")
        return

class Goto_Goal(Goal):

    def __init__(self, Triggers = [], World_Map_Target = None, Destination = None):
        super().__init__(Triggers)
        self.World_Map_Target = World_Map_Target
        self.Destination = Destination

    def At_Ghost_Castle(self):
        print("In Ghost Castle")

        if self.Destination == "GC":
            print("At Location")
            self.Goal_Completed = True

        else:
            print("At Wrong Location")

        return

    def At_Northern_Hollow(self):
        print("In Northern Hollow")

        if self.Destination == "NH":
            print("At Correct Location")
            self.Goal_Completed = True

        else:
            print("At Wrong Location")

        return
    
    def Nav_World_Map(self):
        print("Going to world map target")
        #icon = s.exists(self.World_Map_Target, 2)
        icon = None

        if icon != None:
            print("Found world map target")
            icon.highlight(1).click()
                
        else:
            print("Exiting World Map")
            #s.click(Location(m*s.x+1190, 1040-100*m))    # Location of exit button used because it could be obscured by game cursor
                
        return
        

class Zone_Goal(Goal):

    def __init__(self, Triggers = [], Regions = []):
        super().__init__(Triggers)
        self.Regions = Regions
        self.Region_Clear = False
        self.Entered_Zone = False

    def Loop(self):
        for reg in self.Regions:    # Iterate over distinct regions within the dungeon
            reg.Clear = False

            while not reg.Clear:    # Iterate over possible scenarios and respond accordingly with the respective function
                self.State_Loop()

        print(self, "Goal Completed")

        return
    
    def In_Zone(self):
        self.Entered_Zone = True
        print("In Zone")
        return

    def Nav_Zone_Map(self):
        self.Region_Clear = True
        print("Navigating Zone Map")
        return

    def Check_Chest(self):
        print("Checking Chest")
        return

    def Disarm_Chest(self):
        print("Disarming Chest")
        return

    def Enable_Auto_Battle(self):
        print("Enabling Auto Battle")
        return

    def Zone_Menu(self):
        if self.Entered_Zone:
            self.Goal_Completed = True
            print("Exited Zone")

        print("At Zone Menu")

        return


class Region():

    def __init__(self, Region_Icon, Region_Offsets, Ore_Deposits = [], Ore_Offsets = []):
        self.Region_Icon = Region_Icon
        self.Region_Offsets = Region_Offsets
        self.Ore_Deposits = Ore_Deposits
        self.Ore_Offsets = Ore_Offsets



Goto_NH_Triggers = ["Retry_icon",  "Open_World_Map_Icon",  "Zoom_In_Icon",  "NH_Inn_Icon"]

Goto_NH = Goto_Goal(World_Map_Target = "Northern_Hollow_Icon", Destination = "NH", Triggers = Goto_NH_Triggers)

Goto_GC_Triggers = ["Retry_icon", "Open_World_Map_Icon", "Zoom_In_Icon", "World_Map_icon"]

Goto_GC = Goto_Goal(World_Map_Target = "Ghost_Castle_Icon", Destination = "GC", Triggers = Goto_GC_Triggers)


Stay_Inn_Triggers = ["Retry_icon", "Inn_Stay_Icon", "Inn_Eco_Room_icon", "OK_icon", "Refilled_Icon",
                    "Was_Learned_Icon", "Close_lvl_up", "Level_Up_Next_Icon"]

Stay_Inn = Goal(Triggers = Stay_Inn_Triggers)


Clear_Baileys_Triggers = ["Retry_icon", "In_Dungeon_Icon", "Map_Open_Icon", "Open_Chest_Icon",
                          "Yuzu_Icon", "Chest_Trapped_Icon", "Ghost_Castle_Entrance_Icon", "You_Received",
                          "Defend_Icon"]

Baileys_regions = [
    Region(Region_Icon = "Region_0", Region_Offsets = [-20, 50], Ore_Deposits = "Ore_Deposit_0", Ore_Offsets = [200, 160]),
    Region(Region_Icon = "Region_1", Region_Offsets = [0, 30], Ore_Deposits = None, Ore_Offsets = None),
    Region(Region_Icon = "Region_2", Region_Offsets = [-35, -20], Ore_Deposits = "Ore_Deposit_1", Ore_Offsets = [60, 200]),
    Region(Region_Icon = "Region_3", Region_Offsets = [35, -20], Ore_Deposits = "Ore_Deposit_1", Ore_Offsets = [275, 205]),
    Region(Region_Icon = "Region_4", Region_Offsets = [0, 0], Ore_Deposits = None, Ore_Offsets = None)
]

Clear_Baileys = Zone_Goal(Triggers = Clear_Baileys_Triggers, Regions = Baileys_regions)


All_Triggers = {

        # Generic Triggers
        "Retry_icon" : Goal.Network_Retry,    # **kwargs using get to pass specific args to the function

        # Generic Dungeon Triggers
        "In_Dungeon_Icon" : Zone_Goal.In_Zone,
        "Map_Open_Icon" : Zone_Goal.Nav_Zone_Map,
        "Open_Chest_Icon" : Zone_Goal.Check_Chest,
        "Yuzu_Icon" : Goal.click,       # Chest opener
        "Chest_Trapped_Icon" : Zone_Goal.Disarm_Chest,
        "Defend_Icon" : Zone_Goal.Enable_Auto_Battle,

        # Baileys specific triggers
        "Ghost_Castle_Entrance_Icon" : Zone_Goal.Zone_Menu,
        "You_Received" : Goal.click,
        
        # Generic Map Triggers
        "World_Map_Icon" : Goal.click,
        "Zoom_In_Icon" : Goto_Goal.Nav_World_Map,
        
        # Goto_NH Specific Triggers
        "NH_Inn_Icon" : Goto_Goal.At_Northern_Hollow,
        
        # Goto_GC Specific Triggers
        "Open_World_Map_Icon" : Goto_Goal.At_Ghost_Castle,
        "Ghost_Castle_Entrance_Icon" : Goto_Goal.At_Ghost_Castle,
        
        # Inn Specific Triggers
        "Inn_Icon" : Goal.At_Inn,
        "Inn_Stay_Icon" : Goal.Inn_Menu,
        "Inn_Eco_Room_icon" : Goal.click,
        "OK_icon" : Goal.click,
        "Refilled_Icon" : Goal.Staying_Inn,
        "Was_Learned_Icon" : Goal.click,
        "Close_lvl_up" : Goal.click,
        "Level_Up_Next_Icon" : Goal.click}


Baileys_Macro = [Stay_Inn, Goto_GC, Clear_Baileys, Goto_NH]

while True:
    for goal in Baileys_Macro:
        goal.Loop()