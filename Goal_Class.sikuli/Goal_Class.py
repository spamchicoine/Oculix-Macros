# General goal (unit of a macro) class
class Goal(object):

    def __init__(self, Triggers):
        self.S = screen
        self.icon = None
        self.Goal_Completed = False
        self.Triggers = Triggers
        self.Stayed_Inn = False
        self.Bounty_Reset = False
        
    def Loop(self):
        self.Goal_Completed = False
        self.Stayed_Inn = False
        self.Bounty_Reset = False

        while not self.Goal_Completed:    # Iterate over possible scenarios and respond accordingly with the respective function
            self.State_Loop()

        print(self, "Goal Completed")

        return

    def State_Loop(self):
        for trig in (self.Triggers + Global_Triggers):
            Settings.MinSimilarity = 0.8
            self.icon = Safe_Exists(icon = trig.icon, area = trig.area)
            #self.icon = trig.area.exists(trig.icon,0)

            if self.icon is not None:    # Check if scenario is present
                print(Highlights)
                self.icon.highlight(Highlights)
                print("Found", trig.icon)

                trig.func(self)
                time.sleep(3)
                
            if self.Goal_Completed:
                break

        return


    def Network_Retry(self):
        print("Retrying network connection")

        self.icon = Norm_Region(0.3, 0.5, 0.4, 0.2).exists("Retry_icon.png",1)
        while self.icon != None:
            self.icon.highlight(Highlights).click()
            time.sleep(2)
            self.icon = self.S.exists("Retry_icon.png", 1)

        print("Disconnect cleared")
        return

    def At_Inn(self):
        if self.Stayed_Inn:
            print("Exited Inn")
            self.Goal_Completed = True

        else:
            print("Enter Inn")
            self.icon.click()

        return

    def Inn_Menu(self):
        print("Inn Menu")

        if self.Stayed_Inn:
            print("Exit Inn Menu")
            self.icon = Norm_Region(0.53, 0.45, 0.15, 0.25).exists("Inn_Exit_icon.png", 2)
            if self.icon is not None:
                self.icon.highlight(Highlights).click()

        else:
            print("Staying Inn")
            self.icon.highlight(Highlights).click()

        return

    def Staying_Inn(self):
        self.Stayed_Inn = True
        self.icon.click()
        print("Staying in Inn")
        return

    def At_Adv_Guild(self):
        if self.Bounty_Reset:
            print("Exited Adv Guild")
            self.Goal_Completed = True

        else:
            print("Entering Adv Guild")
            self.icon.click()

        return

    def Adv_Menu(self):
        print("Adv Guild Menu")

        if self.Bounty_Reset:
            self.icon = Norm_Region(0.53, 0.45, 0.15, 0.25).exists("Adv_Guild_Exit_Icon", 0)
            if self.icon is not None:
                print("Exiting Adv Guild")
                self.icon.click()

        else:
            print("Entering Requests")
            self.icon.click()

        return


    def Bounty_List(self):
        print("Bounty List")

        if self.Bounty_Reset:
            self.icon = Norm_Region(0.35, 0.95, 0.1, 0.05).exists("Bounty_List_Exit_Icon", 0)

            if self.icon is not None:
                print("Exiting Bounty List")
                self.icon.click()
        else:
            print("Entering Bounty Wheel")
            self.icon.click()

    def Bounty_Wheel(self):
        print("Bounty Wheel")
        self.icon.click()
        self.icon = Norm_Region(0.45, 0.95, 0.1, 0.05).exists("Bounty_Start_Over_Icon", 0)
        if self.icon is not None:
            print("Reseting Bounties")
            self.Bounty_Reset = True
            time.sleep(1)
            self.icon.click()
            
    def Completed_Bounty(self):
        return

    def Reversal_Death(self):
        Settings.MoveMouseDelay = 0
        Norm_Region(0.5, 0.5 ,0.1, 0.1).click()
        time.sleep(1.52)
        Norm_Region(0.5, 0.5 ,0.1, 0.1).click()
        Settings.MoveMouseDelay = 0.5
        return