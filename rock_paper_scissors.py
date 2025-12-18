import random

def start_game():
    player_score = 0
    computer_score = 0

    choices = ["rock", "paper", "scissors"]

    print("Rock Paper Scissors Game")
    print("Enter rock, paper, or scissors to play\n")

    while True:
        user_choice = input("Your choice: ").strip().lower()

        # Validate input
        if user_choice not in choices:
            print("Invalid input. Please try again.\n")
            continue

        computer_choice = random.choice(choices)

        print("\nYou chose:", user_choice)
        print("Computer chose:", computer_choice)

        # Decision logic
        if user_choice == computer_choice:
            print("Result: Tie")
        elif user_choice == "rock":
            if computer_choice == "scissors":
                print("Result: You win")
                player_score += 1
            else:
                print("Result: Computer wins")
                computer_score += 1
        elif user_choice == "paper":
            if computer_choice == "rock":
                print("Result: You win")
                player_score += 1
            else:
                print("Result: Computer wins")
                computer_score += 1
        else:  # scissors
            if computer_choice == "paper":
                print("Result: You win")
                player_score += 1
            else:
                print("Result: Computer wins")
                computer_score += 1

        print("Score -> You:", player_score, "Computer:", computer_score)

        play_again = input("\nPlay again? (yes/no): ").lower()
        if play_again != "yes":
            print("\nGame ended.")
            print("\n THANK YOU for playing..!")
            break

        print("-" * 30)

# Start the game
start_game()
