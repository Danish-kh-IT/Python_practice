class Person:
  def __init__(self,name,age):
    self.name=name
    self.age=age
    
class Student(Person):
  def __init__(self, name, age,roll_no):
    super().__init__(name, age)
    self.roll_no=roll_no
    
    
  def show_info(self):
    print(f"Detail of person: Name is {self.name} , Age : {self.age} , Roll_No : {self.roll_no}")
      
    
    
p1=Student("Ali",25,100)
p1.show_info()