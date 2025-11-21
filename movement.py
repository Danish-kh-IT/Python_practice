class Vehicle:
  def move(self):
    return 0
  
  
class Car(Vehicle):
  def __init__(self):
    pass
  
  def move(self):
    return print("The car movement slightly fast")
    
class Boat(Vehicle):
  def __init__(self):
    pass
  
  def move(self):
    return print("Boat is floating on the water")
  
  
  
movement=[Car(),Boat()]
for m in movement:
  m.move()

