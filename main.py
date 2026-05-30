import random

computer = random.randint(1,20)

guess = 0

while guess <=3:
    user = int(input("Enter a guess between 1 to 20:"))
    if computer == user:
        print("You Won!")
        break
    elif computer > user:
        print("Your guess is Too low")
        
    elif computer < user:
        print("Your guess is too high")
        
    else:
        print("Invalid input")
    guess+=1

if guess > 3:
    print(f"You lost; the number was {computer}")