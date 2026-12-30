class Zone_Goal(Goal):

    Action_Locations = [Location(Norm_X(0.52), Norm_Y(0.77)),    # Defend
                        Location(Norm_X(0.43), Norm_Y(0.63)),    # Favorite action 1
                        Location(Norm_X(0.56), Norm_Y(0.63)),    # Favorite action 2
                        Location(Norm_X(0.43), Norm_Y(0.69)),    # Favorite action 3
                        Location(Norm_X(0.56), Norm_Y(0.69))]    # Favorite action 4

    def __init__(self, Triggers = None, Regions = None):
        super(Zone_Goal, self).__init__(Triggers)
        self.Regions = Regions
        self.Region_Clear = False
        self.Entered_Zone = False
        self.Current_Region = None
        self.Region_Index = None
        self.Current_Region_Icon = None
        self.MC_Map_Icons = ["MC_Map_Icon_0", "MC_Map_Icon_1", "MC_Map_Icon_2", "MC_Map_Icon_3"]
        self.MC_Map_Icon = None
        self.Action_Index = 0
        self.Stop_Distance = 0

    def Loop(self):
        self.Entered_Zone = False

        for i, reg in enumerate(self.Regions):    # Iterate over distinct regions within the dungeon
            self.Region_Clear = False
            self.Current_Region = reg
            self.Region_Index = i

            while not self.Region_Clear:    # Iterate over possible scenarios and respond accordingly with the respective function
                self.State_Loop()

        print(self, "Goal Completed")

        return

    def In_Zone(self):

        Settings.MinSimilarity = 0.9
        In_Dungeon = False
        
        time.sleep(1)
        self.icon = self.S.exists("In_Dungeon_Icon.png",0)

        if self.icon != None:
            self.icon.highlight(Highlights)
            In_Dungeon = self.icon
        else:
            In_Dungeon = None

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

        Settings.MinSimilarity = Region_Similarity
        print("Checking for region", self.Current_Region.Region_Icon)
        self.Current_Region_Icon = Norm_Region(0.23, 0.1, 0.53, 0.8).exists(self.Current_Region.Region_Icon, 2)

        if self.Current_Region_Icon is not None:
            self.Current_Region_Icon.highlight(Highlights)

            print("Checking for chests in region", self.Current_Region.Region_Icon)

            if not self.Find_Chest():
                # Go to region park position
                print("Call Goto_Park")
                if self.Goto_Park():
                    print("Call Goto_Ore_Deposit")
                    self.Goto_Ore_Deposit() 

        elif self.Current_Region.Zone_Move:
            print("Checking if moved Zone", self.Regions[self.Region_Index+1].Region_Icon)
            self.Current_Region_Icon = Norm_Region(0.23, 0.1, 0.53, 0.8).exists(self.Regions[self.Region_Index+1].Region_Icon, 2)
            if self.Current_Region_Icon is not None:
                print("Region", self.Current_Region.Region_Icon, "Clear")
                self.Region_Clear = True
        

        return

    def Goto_Park(self):
        Settings.MinSimilarity = 0.95
        for i in self.MC_Map_Icons:
            self.MC_Map_Icon = Safe_Exists(area = Norm_Region(0.23, 0.1, 0.53, 0.8), icon = i)

            if self.MC_Map_Icon is not None:
                print("Going to park")
                self.MC_Map_Icon.highlight(Highlights)
                return self.Auto_Move(self.Current_Region_Icon, self.Current_Region.Park_Offsets)

        return False

    def Goto_Ore_Deposit(self):
        print("Here")
        if self.Current_Region.Ore_Deposits is not None:
            print("Going to ore deposit")
            self.Auto_Move(self.Current_Region_Icon, self.Current_Region.Ore_Offsets)

            if not self.Check_Ore():
                return

        print("Region", self.Current_Region, "Clear")
        self.Region_Clear = True

        return

    def Auto_Move(self, Target, Offsets = [0, 0]):
        x = Target.getCenter().x + Offsets[0]
        y = Target.getCenter().y + Offsets[1]

        if (self.MC_Map_Icon is not None) and (self.MC_Map_Icon.contains(Location(x, y))):
                    print("Already at position")
                    return True

        else:
            click(Location(x, y))

            if (y < (240 - 100*m)):
                print("AutoMove Flipped")
                click(Location(x, y + 80))

            else:
                click(Location(x, y - 80))

        return False

    def Find_Chest(self):
        Settings.MinSimilarity = 0.9
        Chest_Icon = self.Current_Region_Icon.exists("Chest_Icon.png", 0)
        Settings.MinSimilarity = 0.7

        if Chest_Icon is not None:
            print("Found chest in region", self.Current_Region)
            Chest_Icon.highlight(Highlights)

            Settings.MinSimilarity = 0.95
            for i in self.MC_Map_Icons:
                self.MC_Map_Icon = Safe_Exists(area = Norm_Region(0.23, 0.1, 0.53, 0.8), icon = i)

                if self.MC_Map_Icon is not None:
                    self.MC_Map_Icon.highlight(Highlights)
                    self.Auto_Move(Chest_Icon)
                    return True

        return False

    def Check_Ore(self):
        print("Checking for ore deposits")
        Deposit_Cleared = False

        while True:

            Settings.MinSimilarity = 0.8
            Ore_Deposit = self.S.exists(self.Current_Region.Ore_Deposits, 4)

            if Ore_Deposit is None:
                print("Ore deposit not detected")
                Settings.MinSimilarity = 0.8
                Ore_Socket = self.S.exists(self.Current_Region.Ore_Socket,d)
                if Ore_Socket != None:
                    Ore_Socket.highlight(Highlights)
                    print("Ore Socket Detected")
                    Deposit_Cleared = True

                break

            else:
                Ore_Deposit.highlight(Highlights)
                self.S.click(self.S.getCenter())
                self.icon = self.S.exists("You_Received.png",d)
                if self.icon != None:
                    self.Check_Received()

        return Deposit_Cleared

    def Check_Received(self):
        print("Checking received")

        self.icon.highlight(Highlights).click()
        self.icon = self.S.exists("Pickaxe_Broken.png",3)
        if self.icon != None:
            time.sleep(3)

        return

    def Check_Chest(self):
        print("Checking Chest")

        Settings.MinSimilarity = 0.8

        self.icon = self.S.exists("Open_Chest_Icon.png",d*4)
        if self.icon != None:
            self.icon.highlight(Highlights).click()
            print("Found Chest")

        return

    def Clear_Chest_Fear(self):
        print("Clearing Chest Fear")

        Settings.MinSimilarity = 0.9
        self.Afraid_of_Traps_icon.highlight(Highlights)
        self.S.wait("MC_icon.png", d).highlight(Highlights).click()    # Open MC char menu
        Paid_Gem_icon = s.wait("Paid_Gem_icon.png",d).highlight(Highlights)    # Wait for menu to load
        self.S.click(Location(Paid_Gem_icon.x + 520, Paid_Gem_icon.y + 450))    # Open inventory
        Treasure_Fever = s.exists("Treasure_Fever.png",d)    # Check if we have a treasure fever

        if Treasure_Fever != None:
            Treasure_Fever.highlight(Highlights).click()
            self.S.wait("MC_icon.png",d).highlight(Highlights).click()
            self.S.wait("Item_List_icon.png",d).highlight(Highlights)
            self.S.click(Location(Paid_Gem_icon.x + 30, Paid_Gem_icon.y + 450))    # Close MC char menu

        Settings.MinSimilarity = 0.8

        return

    def Disarm_Chest(self):
        print("Disarming Chest")

        Settings.WaitScanRate = 30
        Settings.MinSimilarity = 0.9
        Settings.MoveMouseDelay = 0
        
        global Stop_Distance
        global Disarm_Attempts

        Disarms_Left_Region = Norm_Region(0.357, 0.15, 0.02, 0.04)
        Disarm_Region = Norm_Region(0.34, 0.05, 0.32, 0.07)
        left = m*self.S.x + 670
        right = m*self.S.x + 1245
        center = m*self.S.x + 960
        disarm = m*self.S.x + 1110

        for i in range(Disarm_Attempts, 0, -1):
            icon = Safe_Exists(area = Disarms_Left_Region, icon = str(i)+"_Disarms_Left", t = 2)
            
            if icon is not None:
                
                if self.Stop_Distance is 0:

                    s_t = time.time()
                    flag = True
                    while flag:
                        Disarm_Marker = Safe_Exists(icon = "Disarm_Marker", area = Disarm_Region, t = 0)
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
                        Disarm_Marker = Safe_Exists(area = Disarm_Region, icon = "Disarm_Marker", t = 0)
                        if Disarm_Marker:
                            print(Disarm_Marker)
                            
                            if Disarm_Marker.x >= center:
                                self.S.click(Location(950 + m*self.S.x, 650 - 100*m))
        
                                ncenter = Disarm_Marker.x
                                print("At center", ncenter)
        
                                flag =  False
        
                                icon = Safe_Exists(area = Disarms_Left_Region, icon =  str(Disarm_Attempts - 1)+"_Disarms_Left", t = 2)
                                if icon is None:
                                    return
        
                                Disarm_Marker = Safe_Exists(area = Disarm_Region, icon = "Disarm_Marker", t = 1)
        
                                if Disarm_Marker != None:
                                    Stop_Gap = Disarm_Marker.x - ncenter
                                    Stop_Distance = (disarm - Stop_Gap)# - (Stop_Gap/3)
                                    print("Stop_Distance:", Stop_Distance, "Stop_Gap:", Stop_Gap)
        
                                else:
                                    print("Stopped Marker not found")


                        if (time.time() - s_t) > 10:
                            print("Disarm timeout")
                            flag = False
                    
                for i in range(Disarm_Attempts, 0, -1):
                    print("here")
                    icon = Safe_Exists(area = Disarms_Left_Region, icon = str(i)+"_Disarms_Left", t = 2)                
                    if icon is not None:
            
                        s_t = time.time()
                        flag = True
                        while flag:
                            Disarm_Marker = Safe_Exists(area = Disarm_Region, icon = "Disarm_Marker", t = 0)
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
                            Disarm_Marker = Safe_Exists(area = Disarm_Region, icon = "Disarm_Marker", t = 0)
                            if Disarm_Marker:
                                print(Disarm_Marker)
                                
                                if Disarm_Marker.x >= Stop_Distance:
                                    self.S.click(Location(950 + m*self.S.x, 650 - 100*m))
                                    print("At stop point", Disarm_Marker.x)
                                    flag =  False
            
                            if (time.time() - s_t) > 10:
                                print("Disarm timeout")
                                flag = False
                break

        Settings.WaitScanRate = 3
        Settings.MoveMouseDelay = 0.3

        self.Stop_Distance = 0

        return

    def Enable_Auto_Battle(self):
        global Action_List

        if self.Action_Index == 0:
            screen.click(Location(Norm_X(0.36), Norm_Y(0.69)))    # 2x Speed
        
        Starting_Action = self.Action_Index
        for a in range(Starting_Action, len(Action_List)):
            
            icon = Safe_Exists(icon = "Defend_Icon", area = Norm_Region(0.47, 0.72, 0.1, 0.1), t=10)
            if icon is not None:
                print("Action",a)
                icon.highlight(Highlights)
                self.Action_Index = a
                screen.click(self.Action_Locations[Action_List[a]])
                
                icon = Safe_Exists(icon = "OK_Icon", area = Norm_Region(0.5, 0.93, 0.1, 0.06), t=5)
                if icon is not None:
                    print("Ok Action")
                    icon.highlight(Highlights)
                    icon.click()
                
        screen.click(Location(Norm_X(0.64), Norm_Y(0.69)))    # Auto battle icon
        self.Action_Index = 0
        return
            

    def Zone_Menu(self):
        print("At Zone Menu")

        if self.Entered_Zone:
            self.Region_Clear = True
            print("Exited Zone")

        else:
            self.icon.highlight(Highlights)
            self.icon.click()
            print("Entering Zone")

        return