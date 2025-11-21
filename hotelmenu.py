#Define the menu of restaurant

menu={
  "Pizza":350,
  "Pasta":130,
  "Burger":280,
  "Salad":180,
  "Coffee":370
}


#Greet to customer 
print("Welcome to our restaurant")

print("Pizza: Rs350\nPasta: Rs130\nBurger: Rs280\nSalad: Rs180\nCoffee: Rs370")



order_total=0

item_1=input("Enter the name you want to order = ")


if item_1 in menu:
  order_total+=menu[item_1]
  print(f"Your item {item_1} has been added to your order")
else:
  print(f"Ordered item {item_1} is not available yet")
  
  another_order=input("Do you want an other item in order ? (Yes/No) ")
  
  if another_order=="Yes":
    item_2=input("Enter the name of second item = ")
    if item_2 in menu:
      order_total+=menu[item_2]
      print(f"item {item_2} has been added to order")
    else:
      print(f"Ordered item {item_2} is not available!")
      
print(f"The total amount of items to pay is {order_total}")