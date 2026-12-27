# Loop
...# ask: roll the dice 
...# if user y
...# ...Generate two random numbers
...# ...print them 
...# if user n
...# ...print thank you message
...# ...Terminate
...# .Else
...# ...print invalid choice
import random

while True:
    choice = input("Roll the dice? (y/n): ").lower()
    if choice == 'y':
        die1 = random.randint(1,6)
        die2 = random.randint(1,6)
        print(f'({die1},{die2})')
    elif choice == 'n':
        print("Thanks for playing")
        break
    else:
        print("Invalid choice!")