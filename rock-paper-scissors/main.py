import random

rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

game = [rock, paper, scissors]
choice = random.randint(0, len(game)-1)
user_choice = int(input("Press 0 for Rock, 1 for Paper, 2 for Scissors"))
if user_choice < len(game) and user_choice >= 0:
    print(game[user_choice])
    print("Computer chose:")
    print(game[choice])
    if user_choice == choice:
        print("It's a draw")
    elif (choice - user_choice) % 3 == 1:
        print("You lose")
    else:
        print("You win")
else:
    print("invalid input choice either 0, 1 or 2")


