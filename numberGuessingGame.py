import random
winning_number=random.randint(0, 40)
guess_number=int(input("guess the number between 0 to 40 :"))
if(winning_number==guess_number):
  print("YOU WIN!!!!")
elif(guess_number<winning_number):
  print("too low")
elif(guess_number>winning_number):
  print("too high")
else:
  print("You not guessing between 0 to 40") 