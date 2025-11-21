class Student:
  def __init__(self,name,roll_no,marks):
    self.name=name
    self.roll_no=roll_no
    self.marks=marks
    
    
  def calc_total(self):
    return sum(self.marks)
  
  def calc_average(self):
    return self.calc_total()/len(self.marks)
  
  def display_details(self):
     print(f"Name: {self.name}") 
     print(f"Roll No: {self.roll_no}")
     print(f"Marks: {self.marks}")
     print(f"Total Marks: {self.calc_total()}")
     print(f"Average Marks: {self.calc_average():.2f}")
     print("-" * 30)
     
     
s1 = Student("Ali", 1, [85, 90, 78])
s2 = Student("Rizwan", 2, [92, 88, 95])
s3 = Student("Zain", 3, [70, 75, 80])

s1.display_details()
s2.display_details()
s3.display_details()