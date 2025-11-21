class Shape:
  def __init__(self,a):
    self.a=a
    
  def Area(self):
    pass
  
class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def area(self):
        return self.length * self.width



# Rectangle object
r1 = Rectangle(10, 5)
print("Rectangle area:", r1.area())
