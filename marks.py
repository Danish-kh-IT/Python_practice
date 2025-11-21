marks=int(input("Enter your marks :"))
subject=input("Enter the subject here :")

if(marks>=90 and subject=="Math"):
  print("Excellent in Math!")
  
elif(marks>=90 and subject!="Math"):
  print("Excellent in other subject!")
  
else:
  print("Keep improving")