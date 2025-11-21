# Day 2: Conditions Practice

# Q1: Check karo number even hai ya odd
# 👉 User se ek number input lo aur check karo
# Output example: "7 is Odd" or "10 is Even"

number=int(input("Enter the number here: "))
if(number%2==0):
  print(f"The {number} is Even")
else:
  print(f"The {number} is Odd")

# Q2: Voting eligibility
# 👉 User se age input lo
# Agar age >= 18 hai → "You can vote"
# Agar age < 18 hai → "You cannot vote"

age=int(input("Enter your age: "))
if(age>=18):
  print("You can vote")
else:
  print("You cannot vote")
