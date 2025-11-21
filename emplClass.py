class Employee:
  def work(self):
    pass
  
  
class Developer(Employee):
  def __init__(self):
    pass
  
  def work(self):
    return print("Completed tasks by coding")
  
  
class Manager(Employee):
  
  def __init__(self):
    pass
  
  def work(self):
    return ("Assigned tasks to a developer")
  
  
w=Developer()
w.work()