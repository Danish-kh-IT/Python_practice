# Day 5: String Practice

# Q1: Reverse a string
# Example: "Python" -> "nohtyP"

str="Python"
str_reversed=str[::-1]
print(str_reversed)



# Q2: Check if string is Palindrome
# Palindrome = aisi string jo ulta seedha same ho
# Example: "madam" -> Palindrome
# Example: "hello" -> Not Palindrome

string=input("Enter string here :")
if(string==string[::-1]):
  print("string is same")
else:
  print("string is not a same")
