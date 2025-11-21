age=int(input("Enter your age here : "))
nationality=input("Enter your nationality : ")

if(age>=18 and (nationality=="Pakistan" or nationality=="pakistan")):
  print("You can apply for CNIC")
else:
  print("Not eligible")

