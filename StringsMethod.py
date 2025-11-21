name,n=input("Enter your name coma separated ").split(",")
print(f"length of your name is {len(name)}")
print(f"character count in name {name.count(n)}") #case sensitive
print(f"character count in name {name.lower().count(n.lower())}") #case Insensitive
