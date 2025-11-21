# Q1: Student Dictionary
students = {
    "Ali": 85,
    "Zara": 92,
    "Hassan": 78
}

# TODO: Zara ke marks print karo
print(f"Marks of Zara is : {students["Zara"]}")

# TODO: Hassan ke marks update karke 88 kar do
students["Hassan"]=88
print(f"Marks of Hassan after update is : {students['Hassan']}")

# Q2: Fruits Dictionary
fruits = {
    "Apple": 100,
    "Banana": 50,
    "Mango": 120
}

# TODO: Banana ki price print karo

print(f"Price of banana is : {fruits['Banana']}")

# TODO: Naya fruit "Orange": 80 add karo

fruits["Orange"]=80
print(fruits)

# Q3: Loop through dictionary
# TODO: Saare fruits ke names aur prices print karo
for key, value in fruits.items():
    print(f"{key} → {value}")
