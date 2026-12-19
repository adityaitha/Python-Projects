# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

game_over = False
user_data = {}
while not game_over:
    name = input("Enter your name: ")
    bid = int(input("Enter your bid: $"))
    user_data[name] = bid
    restart = input("Are there any other bidders? Type 'yes' or 'no': ").lower()
    print("\n" * 100)
    if restart == "no":
        game_over = True

def finding_highest_bidder():
    winner = ""
    highest_bid = 0
    for person in user_data:
        if user_data[person] > highest_bid:
            highest_bid = user_data[person]
            winner = person
    print(f"The winner is {winner} with a bid of ${highest_bid}")
finding_highest_bidder()

