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
        
        self.icon = self.S.exists(self.World_Map_Target, 2)

        if self.icon != None:
            print("Found world map target")
            self.icon.highlight(1).click()
                
        else:
            print("Exiting World Map")
            self.S.click(Location(m*self.S.x+1190, 1040-100*m))    # Location of exit button used because it could be obscured by game cursor
        
        return