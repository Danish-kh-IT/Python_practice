#class variable

class circle:
  pi=3.14
  def __init__(self,radius,pi):
    self.radius=radius
    
  def calc_circumference(self):
    return 2*circle.pi*self.radius
  
  
c=circle(4)