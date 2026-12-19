import random

def generate_random():
    rand_num = random.randint(1,100)
    return rand_num
logo = r"""  ________                              ___________.__              _______               ___.                 
 /  _____/ __ __   ____   ______ ______ \__    ___/|  |__   ____    \      \  __ __  _____\_ |__   ___________ 
/   \  ___|  |  \_/ __ \ /  ___//  ___/   |    |   |  |  \_/ __ \   /   |   \|  |  \/     \| __ \_/ __ \_  __ \
\    \_\  \  |  /\  ___/ \___ \ \___ \    |    |   |   Y  \  ___/  /    |    \  |  /  Y Y  \ \_\ \  ___/|  | \/
 \______  /____/  \___  >____  >____  >   |____|   |___|  /\___  > \____|__  /____/|__|_|  /___  /\___  >__|   
        \/            \/     \/     \/                  \/     \/          \/            \/    \/     \/       """

print(logo)
print("Welcome to the Number Guessing Game!\nI'm thinking of a number between 1 and 100.")
difficulty = input("Type 'easy' or 'hard: ").lower()
turns = 0
if difficulty == "easy":
    turns = 10
else:
    turns = 5
winner_num = generate_random()
def game(turn):
    while turn != 0:
        print(f"You have {turn} attempts remaining to guess the number.")
        guess = int(input("Make a guess: "))
        if guess == winner_num:
            print("You win!")
            return 0
        elif guess > winner_num:
            print("Too High.\nGuess again.")
        elif guess < winner_num:
            print("Too Low.\nGuess again.")
        turn -= 1
    print("You've run out of guesses run the program again")

game(turns)