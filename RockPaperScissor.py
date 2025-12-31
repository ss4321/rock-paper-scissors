import random

options = ("rock", "paper", "scissors")

print("Rock, Paper, Scissors Game")
print("Type rock, paper, or scissors. Type quit to stop.\n")

while True:
    # get player choice
    player = input("Your choice: ").strip().lower()
    if player == "quit":
        print("Thanks for playing!")
        break
    if player not in options:
        print("Invalid choice. Please type rock, paper, or scissors.")
        continue

    # get computer choice
    computer = random.choice(options)

    print(f"You: {player}")
    print(f"Computer: {computer}")

    # decide winner
    if player == computer:
        print("It's a tie!\n")
    elif (
        (player == "rock" and computer == "scissors") or
        (player == "paper" and computer == "rock") or
        (player == "scissors" and computer == "paper")
    ):
        print("You win!\n")
    else:
        print("You lose!\n")
