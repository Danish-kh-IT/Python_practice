class Student:
  def __init__(self,name,marks,grade="A+"):
    self.name=name
    self.marks=marks
    self.grade=grade
  def result(self):
    print(f"Result of {self.name} : marks are {self.marks} {self.grade}")
    
    
std1=Student("Ali Hassan",970)

std1.result()