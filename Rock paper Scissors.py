import random

choices = ["rock", "paper", "scissor"]

def get_winner(user, computer):
    if user == computer:
        return "draw"
    if (
        (user == "rock" and computer == "scissor") or
        (user == "paper" and computer == "rock") or
        (user == "scissor" and computer == "paper")
    ):
        return "user"
    return "computer"

print("Welcome to rock-Paper-Scissor Game!")
print("Type 'rock', 'paper', or 'scissor' (or 'q' to quit).")

while True:
    user_choice = input("Your choice: ").strip().lower()

    if user_choice == "q":
        print("Thanks for playing!")
        break

    if user_choice not in choices:
        print("Invalid choice. Please type stone, paper, or scissor.")
        continue

    computer_choice = random.choice(choices)
    print(f"Computer chose: {computer_choice}")

    result = get_winner(user_choice, computer_choice)

    if result == "draw":
        print("It's a draw!")
    elif result == "user":
        print("You win!")
    else:
        print("Computer wins!")
