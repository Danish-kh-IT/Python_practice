#sum : 1 to 10 using while loop

n=int(input("Enter your natural number : "))
total=0
i=0
while(i<=n):
  total+=i
  i=i+1
print(f"sum of 1 to 10 numbers : {total}")
