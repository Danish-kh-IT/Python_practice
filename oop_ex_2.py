class Laptop:
  def __init__(self,brand_name,model_name,price):
    self.brand_name=brand_name
    self.model_name=model_name
    self.price=price
    
  def apply_percentage(self,num):
      off_price=(num/100)*self.price
      return self.price-off_price
    
laptop1=Laptop("Dell","Latitude",50000)
laptop2=Laptop("Lenovo","Ideapad310",60000)
  
print(laptop1.apply_percentage(40))