n1=int(input("Enter the 1st number here : ",))
n2=int(input("Enter the 2nd number here : ",))
n3=int(input("Enter the 3rd number here : ",))

if(max(n1,n2,n3)): 
  print(f"{n1} is greater number")
elif(n2>n1 and n2>n3):
  print(f"{2} is greater number")
else:
  print(f"{n3} is greater number")
  
