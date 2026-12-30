class Goto_Goal(Goal):

    def __init__(self, Triggers = None, Target = None, Destination = None):
        super(Goto_Goal, self).__init__(Triggers)
        self.Target = Target
        self.Destination = Destination
        self.At_Location = False

    def Loop(self):
        self.At_Location = False

        Goal.Loop(self)

        return


    def At_Location(self, location):
        print("In", location)

        if self.Destination == location:
            print("At Correct Location")
            self.Goal_Completed = True

        else:
            print("At Wrong Location")
            self.At_Location = False

        return

    def Nav_World_Map(self):
        print("Going to world map target")

        self.icon = self.S.exists(self.Target, 2)

        if self.icon is not None:
            print("Found world map target")
            self.At_Location = True
            self.icon.highlight(Highlights).click()

        else:
            print("Exiting World Map")
            self.S.click(Location(m*self.S.x+1190, 1040-100*m))    # Location of exit button used because it could be obscured by game cursor

        return

    def Open_Nav(self):
        if not self.At_Location:
            print("Opening Nav")
            self.icon.click()
            
        return
            