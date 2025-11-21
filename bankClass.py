class BankAccount:
  def __init__(self,balance=15000):
    self.balance=balance
    
    
  def deposit(self,amount):
    self.balance+=amount
    print(f"Deposit amount of : {self.balance}")
    
  def withdraw(self,amount):
    if amount<=self.balance:
      self.balance-=amount
      print(f"Withdraw amount of : {self.balance}")
    else:
      print("Insufficient balance!")
        
    
    
Amount=BankAccount()

Amount.deposit(40000)

Amount.withdraw(20000)