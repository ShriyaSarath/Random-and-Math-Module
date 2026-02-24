import random

playing = True
number = random.randint(0,9)

print("I will generate a number from 0 to 9, you have to guess the number one digit at a time.")
print("The game ends when you get one hero!!!!")

while playing:
    guess = input("Give your best guess!! /n ")
    if number == guess:
     print("You won the game!!!!")
     print("The number was",number)
     break
    else:
     print("Your guess is'nt quite right,Try again!!!")
