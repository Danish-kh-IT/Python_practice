class Phone:
  def __init__(self,brand,model,price):
    self.brand=brand
    self.model=model
    self.price=price
  
  def make_a_call(self,phone_number):
    print(f"calling {phone_number}...")
    
    
  def full_name(self):
    return f"{self.brand} {self.model_name}"
  
  
phone1=Phone("Nokia","205",1000)
print(phone1.price) 