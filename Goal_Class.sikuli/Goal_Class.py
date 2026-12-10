# General goal (unit of a macro) class
class Goal(object):

	def __init__(self, Triggers):
		self.S = screen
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
		for trig in (self.Triggers + Global_Triggers):
			Settings.MinSimilarity = 0.8
			self.icon = trig.area.exists(trig.icon,0)

			if self.icon is not None:    # Check if scenario is present
				self.icon.highlight(1)
				print("Found", trig.icon)

				trig.func(self)
				time.sleep(1)
            
                
		return

	def Safe_Click(self):
		click(self.icon)
		return

	def Network_Retry(self):
		print("Retrying network connection")
		
		self.icon = self.S.exists("Retry_icon.png",1)
		while self.icon != None:
			self.icon.highlight(1).click()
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
			self.icon = self.S.exists("Inn_Exit_icon.png", 2)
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
