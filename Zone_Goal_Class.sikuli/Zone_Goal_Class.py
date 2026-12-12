class Zone_Goal(Goal):

    def __init__(self, Triggers = None, Regions = None):
        super(Zone_Goal, self).__init__(Triggers)
        self.Regions = Regions
        self.Region_Clear = False
        self.Entered_Zone = False
        self.Current_Region = None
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
            self.icon = self.S.exists("In_Dungeon_Icon.png",0)
    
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
        Reg = Norm_Region(0.23, 0.1, 0.53, 0.8).exists(self.Current_Region.Region_Icon, 2)
        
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
                    self.icon = Norm_Region(0.23, 0.1, 0.53, 0.8).exists(i,0)
                            
                    if (self.icon != None) and (self.icon.getScore() <= 1.0):
                        print(self.icon.getScore(),"yoyo")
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
            Ore_Deposit = self.S.exists(self.Current_Region.Ore_Deposits, 4)
        
            if Ore_Deposit is None:
                print("Ore deposit not detected")
                Settings.MinSimilarity = 0.7
                Ore_Socket = self.S.exists(self.Current_Region.Ore_Socket,d)
                if Ore_Socket != None:
                    Ore_Socket.highlight(1)
                    print("Ore Socket Detected")
                    Deposit_Cleared = True
                    
                break
    
            else:
                Ore_Deposit.highlight(1)
                self.S.click(self.S.getCenter())
                self.icon = self.S.exists("You_Received.png",d)
                if self.icon != None:
                    self.Check_Received()
        
        return Deposit_Cleared

    def Check_Received(self):
        print("Checking received")
        
        self.icon.highlight(1).click()
        self.icon = self.S.exists("Pickaxe_Broken.png",3)
        if self.icon != None:
            time.sleep(3)
        
        return

    def Check_Chest(self):
        print("Checking Chest")
        
        Settings.MinSimilarity = 0.8
        
        self.icon = self.S.exists("Open_Chest_Icon.png",d*4)
        if self.icon != None:
            self.icon.highlight(1).click()
            print("Found Chest")
        
        return

    def Clear_Chest_Fear(self):
        print("Clearing Chest Fear")
        
        Settings.MinSimilarity = 0.9
        self.Afraid_of_Traps_icon.highlight(1)
        self.S.wait("MC_icon.png", d).highlight(1).click()    # Open MC char menu
        Paid_Gem_icon = s.wait("Paid_Gem_icon.png",d).highlight(1)    # Wait for menu to load
        self.S.click(Location(Paid_Gem_icon.x + 520, Paid_Gem_icon.y + 450))    # Open inventory
        Treasure_Fever = s.exists("Treasure_Fever.png",d)    # Check if we have a treasure fever
        
        if Treasure_Fever != None:
            Treasure_Fever.highlight(1).click()
            self.S.wait("MC_icon.png",d).highlight(1).click()
            self.S.wait("Item_List_icon.png",d).highlight(1)
            self.S.click(Location(Paid_Gem_icon.x + 30, Paid_Gem_icon.y + 450))    # Close MC char menu

        Settings.MinSimilarity = 0.8
        
        return

    def Disarm_Chest(self):
        print("Disarming Chest")
        
        Settings.WaitScanRate = 30
        Settings.MinSimilarity = 0.9
        Settings.MoveMouseDelay = 0
        global Stop_Distance
        Disarms_Left_Region = Region(m*self.S.x + 685, 160 - 100*m, 40, 40)
        Disarm_Region = Region(m*self.S.x + 650, 55 - 100*m, 632, 70)
        left = m*self.S.x + 670
        right = m*self.S.x + 1245
        center = m*self.S.x + 960
        disarm = m*self.S.x + 1110
    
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
                        self.S.click(Location(950 + m*self.S.x, 650 - 100*m))
                        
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
                        self.S.click(Location(950 + m*self.S.x, 650 - 100*m))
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
        
        self.S.click(Location(m*self.S.x + 690, m*self.S.y + 750))
        time.sleep(2)
        
        for i in range(1,Sheli_Order):
            self.icon.click()
            time.sleep(2)
    
        self.S.click(Location(m*self.S.x + 1100, m*self.S.y + 680))
        time.sleep(2)
        self.S.click(Location(m*self.S.x + 1000, m*self.S.y + 1025))
        time.sleep(0.2)
        self.S.click(Location(m*self.S.x + 1250, m*self.S.y + 750))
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