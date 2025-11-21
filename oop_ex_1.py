class Laptop:
  def __init__(self,brand_name,model_name,price):
    self.brand_name=brand_name
    self.model_name=model_name
    self.price=price
    
p1=Laptop("Dell","Latitude","50000Rs")
p2=Laptop("Lenovo","Ideapad310","60000Rs")
    
    
print(p1.brand_name,p1.model_name,p1.price)