# ask user name and print back name in reverse order

user_name=input("Enter your name here :")
user_reverse=user_name[-1::-1] #[::-1]
print(f"Before reverse name is : {user_name}")

print(f"After reverse name is : {user_reverse}")