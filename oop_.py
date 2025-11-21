class Person:
  def __init__(self,first_name,last_name,age):
    self.first_name=first_name
    self.last_name=last_name
    self.age=age
    

p1=Person("Danial","Raza","24")

p2=Person("Salman","Ali","20")

print(p1.first_name,p1.last_name,p1.age)