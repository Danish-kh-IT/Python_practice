class Phone:
  def __init__(self,brand,model,price):
    self.brand=brand
    self.model=model
    self.price=price
    
  
  def make_a_call(self,phone_number):
    print(f"calling {phone_number}...")
    
    
  def full_name(self):
    return f"{self.brand} {self.model}"
  


class Smartphone(Phone):  #Derived Class
  def __init__(self,brand,model,price,ram,internal_memory,rear_camera):
    #two Ways
    # Phone.__init__(self,brand,model,price) #Uncommon way
    
    super().__init__(brand,model,price) #common way
    self.ram=ram
    self.internal_memory=internal_memory
    self.rear_camera=rear_camera
  
  
  #inherit from phone class
  # def make_a_call(self,phone_number):
  #   print(f"calling {phone_number}...")
    
    
  # def full_name(self):
  #   return f"{self.brand} {self.model}"
  
  
  
class Smartphone2(Phone):  #Derived Class
  def __init__(self,brand,model,price,ram,internal_memory,rear_camera):
    #two Ways
    # Phone.__init__(self,brand,model,price) #Uncommon way
    
    super().__init__(brand,model,price) #common way
    self.ram=ram
    self.internal_memory=internal_memory
    self.rear_camera=rear_camera
  
  
# phone=Phone("nokia","1100",3000)
# smartphone=Smartphone("onePlus","5",300000,"6 GB","64 GB","20 MP")
# print(phone.full_name())
# print(smartphone.full_name() + f" and price is {smartphone.price}")

#Multilevel inheritance 
class FlagshipPhone(Smartphone):
  def __init__(self,brand,model,price,ram,internal_memory,rear_camera,front_camera):
    super().__init__(brand,model,price,ram,internal_memory,rear_camera)
    self.front_camera=front_camera
    
    
smartphone=Smartphone("Oneplus","5",30000,"8 GB","128 GB", "55 MP")
oneplus=FlagshipPhone("Oneplus","5",30000,"8 GB","128 GB", "55 MP","18 MP")

print(oneplus.full_name)

print(help(smartphone))


 