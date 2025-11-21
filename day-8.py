# Day 8: Functions Practice

# Q1: Function to add two numbers
# Example: add_numbers(10, 20) -> 30


def add_numbers(a,b):
  result=a+b
  print(f"The sum of numbers are :{result}")
add_numbers(20,40)


# Q2: Function to check even or odd
# Example: check_number(7) -> "Odd number"

def check_number(n):
  if(n%2==0):
    print(f"{n} is Even ")
  else:
    print(f"{n} is Odd")
check_number(5)

# Q3: Function to find maximum number from a list (without using max())
# Example:  -> 9

def find_max(numbers):
    maximum = numbers[0]  
    for num in numbers:
        if num > maximum:
            maximum = num
    return maximum

print("Max:", find_max([4, 9, 1, 7]))
  



# Q4: Function with default parameter
# Example:
# print_student("Ali", 90) -> Ali → 90
# print_student("Zara") -> Zara → 0
def student_data(name,marks=0):
   print(f"{name},{marks}")
   
student_data("Ali",90)
student_data("zara",)