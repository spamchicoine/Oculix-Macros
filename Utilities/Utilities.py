import os
import time

# Globals
s = Screen(1)
m = True

Set_Sheli = False
Sheli_Order = 2
d = 10
Stop_Distance = 0

# Load images
Shared_Image_Path = r"C:\Users\Meronamsamho\Documents\Macros\Assets\Shared_Images"
#Shared_Image_Path = r"C:\Users\OEM\Documents\GitHub\Oculix-Macros\Assets\Shared_Images"
for root, dirs, files in os.walk(Shared_Image_Path):
    addImagePath(root)

# General goal (unit of a macro) class
class Goal(object):

    def __init__(self, Triggers):
        self.icon = None
        self.Goal_Completed = False
        self.Triggers = Triggers
        self.Stayed_Inn = False

    def Loop(self):
        self.Goal_Completed = False
        self.Stayed_Inn = False

        while not self.Goal_Completed:    # Iterate over possible scenarios and respond accordingly with the respective function
            self.State_Loop()

        print(self, "Goal Completed")

        return
    
    def State_Loop(self):
        
        for trig in self.Triggers:

            Settings.MinSimilarity = 0.8
            self.icon = s.exists(trig+".png",0)

            if self.icon is not None:    # Check if scenario is present
                self.icon.highlight(1)
                print("Found", trig)

                All_Triggers[trig](self)
            
                
        return

    def Safe_Click(self):
        click(self.icon)
        return

    def Network_Retry(self):
        print("Retrying network connection")
        
        self.icon = s.exists("Retry_icon.png",1)
        while self.icon != None:
            self.icon.highlight(1).click()
            time.sleep(2)
            self.icon = s.exists("Retry_icon.png", 1)
        
        print("Disconnect cleared")
        return

    def At_Inn(self):
        
        if self.Stayed_Inn:
            print("Exited Inn")
            self.Goal_Completed = True

        else:
            print("Enter Inn")
            self.icon.highlight(1).click()
        
        return

    def Inn_Menu(self):
        print("Inn Menu")
        
        if self.Stayed_Inn:
            print("Exit Inn Menu")
            self.icon = s.exists("Inn_Exit_icon.png", 2)
            if self.icon is not None:
                self.icon.highlight(1).click()
                        
        else:
            print("Staying Inn")
            self.icon.highlight(1).click()
        
        return

    def Staying_Inn(self):
        self.Stayed_Inn = True
        self.icon.click()
        print("Staying in Inn")
        return

class Goto_Goal(Goal):

    def __init__(self, Triggers = None, World_Map_Target = None, Destination = None):
        super(Goto_Goal, self).__init__(Triggers)
        self.World_Map_Target = World_Map_Target
        self.Destination = Destination


    def At_Location(self, location):
        print("In", location)

        if self.Destination == location:
            print("At Correct Location")
            self.Goal_Completed = True
            
        else:
            print("At Wrong Location")

        return
    
    def Nav_World_Map(self):
        print("Going to world map target")
        
        self.icon = s.exists(self.World_Map_Target, 2)

        if self.icon != None:
            print("Found world map target")
            self.icon.highlight(1).click()
                
        else:
            print("Exiting World Map")
            s.click(Location(m*s.x+1190, 1040-100*m))    # Location of exit button used because it could be obscured by game cursor
        
        return
        

class Zone_Goal(Goal):

    def __init__(self, Triggers = None, Regions = None):
        super(Zone_Goal, self).__init__(Triggers)
        self.Regions = Regions
        self.Region_Clear = False
        self.Entered_Zone = False
        self.MC_Map_Icons = ["MC_Map_Icon_0", "MC_Map_Icon_1", "MC_Map_Icon_2", "MC_Map_Icon_3"]

    def Loop(self):
        self.Entered_Zone = False
        
        for reg in self.Regions:    # Iterate over distinct regions within the dungeon
            self.Region_Clear = False
            self.Current_Region = reg

            while not self.Region_Clear:    # Iterate over possible scenarios and respond accordingly with the respective function
                self.State_Loop()

        print(self, "Goal Completed")

        return
    
    def In_Zone(self):
        
        Settings.MinSimilarity = 0.9    
        In_Dungeon = False
            
        for i in range(2):
            time.sleep(1)
            self.icon = s.exists("In_Dungeon_Icon.png",0)
    
            if self.icon != None:
                self.icon.highlight(1)
                In_Dungeon = self.icon
            else:
                In_Dungeon = None
                break
                
        if In_Dungeon:
            self.Entered_Zone = True
            self.Open_Map()
                
        print("In Dungeon", In_Dungeon)
        Settings.MinSimilarity = 0.8
        
        print("In Zone")

        return

    def Open_Map(self):
        print("Opening map")
        
        Settings.MoveMouseDelay = 0
        click(Location(self.icon.x, self.icon.y - 100))
        time.sleep(1)
            
        Settings.MoveMouseDelay = 0.3
        return

    def Nav_Zone_Map(self):
        
        Settings.MinSimilarity = 0.7
        print("Checking for region", self.Current_Region.Region_Icon)
        Reg = s.exists(self.Current_Region.Region_Icon, 2)
        
        if Reg != None:
            Reg.highlight(1)
            
            Settings.MinSimilarity = 0.9
            print("Checking for chests in region", self.Current_Region.Region_Icon)
            self.icon = Reg.exists("Chest_Icon.png",2)
            Settings.MinSimilarity = 0.7
    
            if self.icon is not None:
                print("Found chest in region", self.Current_Region)
                self.icon.click()
                
                if (self.icon.y < (240 - 100*m)):
                    print("AutoMove Flipped")
                    click(Location(self.icon.getCenter().x, self.icon.getCenter().y + 80))
                                
                else:
                    click(Location(self.icon.getCenter().x, self.icon.getCenter().y - 80))
                    
                time.sleep(10)
            
            else:
                # Go to region park position
                Settings.MinSimilarity = 0.95
                for i in self.MC_Map_Icons:
                    self.icon = s.exists(i,0)
                            
                    if self.icon != None:
                        self.icon.highlight(1)
                        
                        if self.icon.contains(Location(Reg.getCenter().x + self.Current_Region.Park_Offsets[0], Reg.getCenter().y + self.Current_Region.Park_Offsets[1])):
                            print("Already at park position")
                            
                            if self.Current_Region.Ore_Deposits is not None:
                                print("Going to ore deposit")
                                
                                if self.icon.contains(Location(Reg.x + self.Current_Region.Ore_Offsets[0], Reg.y + self.Current_Region.Ore_Offsets[1])):
                                    print("Already at ore deposit")
                                else:
                                    click(Location(Reg.x + self.Current_Region.Ore_Offsets[0], Reg.y + self.Current_Region.Ore_Offsets[1]))
                                    click(Location(Reg.x + self.Current_Region.Ore_Offsets[0], Reg.y + self.Current_Region.Ore_Offsets[1] - 80))
                                    time.sleep(5)
                                
                                if self.Check_Ore():
                                    print("Region", self.Current_Region, "Clear")
                                    self.Region_Clear = True
                            else:
                                print("Region", self.Current_Region, "Clear")
                                self.Region_Clear = True
                                
                        else:
                            click(Location(Reg.getCenter().x + self.Current_Region.Park_Offsets[0], Reg.getCenter().y + self.Current_Region.Park_Offsets[1]))

                            if ((Reg.getCenter().y + self.Current_Region.Park_Offsets[1]) < (240 - 100*m)):
                                print("AutoMove Flipped")
                                click(Location(Reg.getCenter().x + self.Current_Region.Park_Offsets[0], Reg.getCenter().y + self.Current_Region.Park_Offsets[1] + 80))
                                
                            else:
                                click(Location(Reg.getCenter().x + self.Current_Region.Park_Offsets[0], Reg.getCenter().y + self.Current_Region.Park_Offsets[1] - 80))
                            
                        break
    
                else:
                    print("No ore deposit")
                
                       
        return
    
    def Check_Ore(self):
        print("Checking for ore deposits")
        Deposit_Cleared = False
        
        while True:
    
            Settings.MinSimilarity = 0.8
            Ore_Deposit = s.exists(self.Current_Region.Ore_Deposits, 4)
        
            if Ore_Deposit is None:
                print("Ore deposit not detected")
                Settings.MinSimilarity = 0.7
                Ore_Socket = s.exists("Ore_Socket.png",d)
                if Ore_Socket != None:
                    Ore_Socket.highlight(1)
                    print("Ore Socket Detected")
                    Deposit_Cleared = True
                    
                break
    
            else:
                Ore_Deposit.highlight(1)
                s.click(s.getCenter())
                self.icon = s.exists("You_Received.png",d)
                if self.icon != None:
                    self.Check_Received()
        
        return Deposit_Cleared

    def Check_Received(self):
        print("Checking received")
        
        self.icon.highlight(1).click()
        self.icon = s.exists("Pickaxe_Broken.png",3)
        if self.icon != None:
            time.sleep(3)
        
        return

    def Check_Chest(self):
        print("Checking Chest")
        
        Settings.MinSimilarity = 0.8
        
        self.icon = s.exists("Open_Chest_Icon.png",d*4)
        if self.icon != None:
            self.icon.highlight(1).click()
            print("Found Chest")
        
        return

    def Clear_Chest_Fear(self):
        print("Clearing Chest Fear")
        
        Settings.MinSimilarity = 0.9
        self.Afraid_of_Traps_icon.highlight(1)
        s.wait("MC_icon.png", d).highlight(1).click()    # Open MC char menu
        Paid_Gem_icon = s.wait("Paid_Gem_icon.png",d).highlight(1)    # Wait for menu to load
        s.click(Location(Paid_Gem_icon.x + 520, Paid_Gem_icon.y + 450))    # Open inventory
        Treasure_Fever = s.exists("Treasure_Fever.png",d)    # Check if we have a treasure fever
        
        if Treasure_Fever != None:
            Treasure_Fever.highlight(1).click()
            s.wait("MC_icon.png",d).highlight(1).click()
            s.wait("Item_List_icon.png",d).highlight(1)
            s.click(Location(Paid_Gem_icon.x + 30, Paid_Gem_icon.y + 450))    # Close MC char menu

        Settings.MinSimilarity = 0.8
        
        return

    def Disarm_Chest(self):
        print("Disarming Chest")
        
        Settings.WaitScanRate = 30
        Settings.MinSimilarity = 0.9
        Settings.MoveMouseDelay = 0
        global Stop_Distance
        Disarms_Left_Region = Region(m*s.x + 685, 160 - 100*m, 40, 40)
        Disarm_Region = Region(m*s.x + 650, 55 - 100*m, 632, 70)
        left = m*s.x + 670
        right = m*s.x + 1245
        center = m*s.x + 960
        disarm = m*s.x + 1110
    
        #icon = Disarms_Left_Region.exists("3_Disarms_Left.png", 2)
        icon = Disarms_Left_Region.exists("2_Disarms_Left.png",2)
        if icon != None:
    
            s_t = time.time()
            flag = True
            while flag:
                Disarm_Marker = Disarm_Region.exists("Disarm_Marker.png",0)
                if Disarm_Marker:
                    print(Disarm_Marker)
                    if Disarm_Marker.x <= left:
                        print("At left", Disarm_Marker.x)
                        flag = False
                        
                if (time.time() - s_t) > 10:
                    print("Disarm timeout")
                    flag = False
                        
            
            flag = True
            while flag:
                Disarm_Marker = Disarm_Region.exists("Disarm_Marker.png",0)
                if Disarm_Marker:
                    print(Disarm_Marker)
                    
                    if Disarm_Marker.x >= center:
                        s.click(Location(950+s.x*m, 650 - 100*m))
                        
                        ncenter = Disarm_Marker.x
                        print("At center", ncenter)
                        
                        flag =  False
                    
                        icon = Disarms_Left_Region.exists("1_Disarms_Left.png",2)
                        if icon is None:
                            return
                    
                        Disarm_Marker = Disarm_Region.exists("Disarm_Marker.png",1)
    
                        if Disarm_Marker != None:
                            Stop_Gap = Disarm_Marker.x - ncenter
                            Stop_Distance = (disarm - Stop_Gap)# - (Stop_Gap/3)
                            print("Stop_Distance:", Stop_Distance, "Stop_Gap:", Stop_Gap)
                            
                        else:
                            print("Stopped Marker not found")
                                    
    
                if (time.time() - s_t) > 10:
                    print("Disarm timeout")
                    flag = False
                        
        #icon = Disarms_Left_Region.exists("2_Disarms_Left.png",2)
        jcon = Disarms_Left_Region.exists("1_Disarms_Left.png", 2)
        if icon != None or jcon != None:
    
            s_t = time.time()
            flag = True
            while flag:
                Disarm_Marker = Disarm_Region.exists("Disarm_Marker.png",0)
                if Disarm_Marker:
                    print(Disarm_Marker)
                    if Disarm_Marker.x <= left:
                        print("At left", Disarm_Marker.x)
                        flag = False
    
                if (time.time() - s_t) > 10:
                    print("Disarm timeout")
                    flag = False
                    
            s_t = time.time()
            flag = True
            while flag:
                Disarm_Marker = Disarm_Region.exists("Disarm_Marker.png",0)
                if Disarm_Marker:
                    print(Disarm_Marker)
                    if Disarm_Marker.x >= Stop_Distance:
                        s.click(Location(950+s.x*m, 650 - 100*m))
                        print("At stop point", Disarm_Marker.x)
                        flag =  False
    
                if (time.time() - s_t) > 10:
                    print("Disarm timeout")
                    flag = False
                    
        Settings.WaitScanRate = 3
        Settings.MoveMouseDelay = 0.3
        
        return

    def Enable_Auto_Battle(self):
        global Set_Sheli
        global Sheli_Order

        print("Enabling Auto Battle")
        
        s.click(Location(m*s.x + 690, m*s.y + 750))
        time.sleep(2)
        
        for i in range(1,Sheli_Order):
            self.icon.click()
            time.sleep(2)
    
        s.click(Location(m*s.x + 1100, m*s.y + 680))
        time.sleep(2)
        s.click(Location(m*s.x + 1000, m*s.y + 1025))
        time.sleep(0.2)
        s.click(Location(m*s.x + 1250, m*s.y + 750))
        time.sleep(1)
        
    
        return

    def Zone_Menu(self):
        print("At Zone Menu")

        if self.Entered_Zone:
            self.Region_Clear = True
            print("Exited Zone")

        else:
            self.icon.highlight(1).click()
            print("Entering Zone")

        return



class Zone_Region():

    def __init__(self, Region_Icon, Park_Offsets = None, Ore_Deposits = None, Ore_Offsets = None):
        self.Region_Icon = Region_Icon
        self.Park_Offsets = Park_Offsets
        self.Ore_Deposits = Ore_Deposits
        self.Ore_Offsets = Ore_Offsets


Goto_NH_Triggers = ["Retry_icon",  "Open_World_Map_Icon", "Zoom_In_Icon",  "At_NH_Icon"]

Goto_NH = Goto_Goal(World_Map_Target = "NH_Icon", Destination = "NH", Triggers = Goto_NH_Triggers)

Goto_GC_Triggers = ["Retry_icon", "At_GC_Icon", "Zoom_In_Icon", "World_Map_Icon"]

Goto_GC = Goto_Goal(World_Map_Target = "GC_Icon", Destination = "GC", Triggers = Goto_GC_Triggers)

Goto_HI_Triggers = ["Retry_icon",  "Open_World_Map_Icon", "Zoom_In_Icon",  "At_HI_Icon"]

Goto_HI = Goto_Goal(World_Map_Target = "HI_Icon", Destination = "HI", Triggers = Goto_HI_Triggers)

Goto_AW_Triggers = ["Retry_icon", "At_AW_Icon", "Zoom_In_Icon", "World_Map_Icon"]

Goto_AW = Goto_Goal(World_Map_Target = "AW_Icon", Destination = "AW", Triggers = Goto_AW_Triggers)


Stay_Inn_Triggers = ["Retry_icon", "Inn_Stay_Icon", "Inn_Eco_Room_icon", "OK_icon", "Refilled_Icon",
                    "Was_Learned_Icon", "Close_lvl_up", "Level_Up_Next_Icon", "Inn_Icon"]

Stay_Inn = Goal(Triggers = Stay_Inn_Triggers)


All_Triggers = {

        # Generic Triggers
        "Retry_icon" : Goal.Network_Retry,    # **kwargs using get to pass specific args to the function

        # Generic Dungeon Triggers
        "In_Dungeon_Icon" : Zone_Goal.In_Zone,
        "Map_Open_Icon" : Zone_Goal.Nav_Zone_Map,
        "Open_Chest_Icon" : Goal.Safe_Click,
        "Yuzu_Icon" : Goal.Safe_Click,       # Chest opener
        "Chest_Trapped_Icon" : Zone_Goal.Disarm_Chest,
        "Defend_Icon" : Zone_Goal.Enable_Auto_Battle,

        # Specific Dungeon triggers
        "Ghost_Castle_Entrance_Icon" : Zone_Goal.Zone_Menu,
        "You_Received" : Zone_Goal.Check_Received,
        "AW_B1F_Entrance" : Zone_Goal.Zone_Menu,
        
        # Generic Map Triggers
        "World_Map_Icon" : Goal.Safe_Click,
        "Zoom_In_Icon" : Goto_Goal.Nav_World_Map,
        
        # Goto Specific Triggers
        
        "Open_World_Map_Icon" : Goal.Safe_Click,
        "At_GC_Icon" : lambda self: Goto_Goal.At_Location(self, "GC"),
        "At_AW_Icon" :  lambda self: Goto_Goal.At_Location(self, "AW"),
        "At_HI_Icon" : lambda self: Goto_Goal.At_Location(self, "HI"),
        "At_NH_Icon" : lambda self: Goto_Goal.At_Location(self, "NH"),
        
        
        # Inn Specific Triggers
        "Inn_Icon" : Goal.At_Inn,
        "Inn_Stay_Icon" : Goal.Inn_Menu,
        "Inn_Eco_Room_icon" : Goal.Safe_Click,
        "OK_icon" : Goal.Safe_Click,
        "Refilled_Icon" : Goal.Staying_Inn,
        "Was_Learned_Icon" : Goal.Safe_Click,
        "Close_lvl_up" : Goal.Safe_Click,
        "Level_Up_Next_Icon" : Goal.Safe_Click}


