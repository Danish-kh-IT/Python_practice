class Calculator:
  def __init__(self,number1,number2):
    self.number1=number1
    self.number2=number2
    
  def add(self):
    print(f"Addition of two numbers from add method : {self.number1+self.number2}")
    
  def sub(self):
    print(f"Subtraction of two numbers from sub method : {self.number1-self.number2}")
    
  def product(self):
    print(f"Multiplication of two numbers from product method : {self.number1*self.number2}")
    
  def division(self):
    print(f"Division of two numbers from divide method : {self.number1//self.number2}")
    
    
n=Calculator(20,5)


n.add()
n.sub()
n.product()
n.division()
    
    
    