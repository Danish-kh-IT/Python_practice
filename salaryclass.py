class Employee:
  def __init__(self,name,salary):
    self.name=name
    self.salary=salary

  def salary_calc(self):
    s=self.salary*12
    print(f"Annual salary of {self.name} is {s}")   
    
amount=Employee("Raza Tahir",10000)

amount.salary_calc()