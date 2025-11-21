class Car:
  def __init__(self,brand,model):
    self.brand=brand
    self.model=model
    
  def info(self):
    print(f"Information of car : name is {self.brand} and model is {self.model}")
    


car_detail=Car("Honda",2025)

car_detail.info()
