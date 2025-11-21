class Vehicle:
  def __init__(self,brand):
    self.brand=brand
    
class Car(Vehicle):
  def __init__(self, brand,model):
    super().__init__(brand)
    self.model=model
  
  def show_info(self):
    print(f"Car brand: {self.brand},Model:{self.model}")
    
c1=Car("Honda",2025)

c1.show_info()