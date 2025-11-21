# Day 3: Loops Practice

# Q1: 1 se 10 tak numbers print karo
# Output: 1 2 3 4 5 6 7 8 9 10

# for i in range(1,11):
#   print(i)



# Q2: 1 se 100 tak ke even numbers print karo
# Hint: if condition ka use karna ho sakta hai, ya step in range
# Output: 2 4 6 ... 100
for i in range(1,101):
  if(i%2==0):
    print(f"The Even numbers between 1 to 100 is :{i}")