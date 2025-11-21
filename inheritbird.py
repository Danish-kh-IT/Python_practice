class Bird:
  def fly(self):
    print("birds are flying")
    
class Eagle(Bird):
  def __init__(self):
    super().__init__()
    
    print("Eagle is sharp bird.")
    
    
  def fly(self):
      print("Eagle flies high in the sky!")
      
      
class Penguin(Bird):
  def __init__(self):
    super().__init__()
    
    print("Penguin is a intelligent bird")
    
    
  def fly(self):
      print("Penguins cannot fly, but they can swim!")
  
eagle=Eagle()
penguin=Penguin()

eagle.fly()
penguin.fly()