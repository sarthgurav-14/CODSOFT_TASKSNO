
import random

def play_game():
    user_score = 0
    computer_score = 0
    choices = ["rock", "paper", "scissors"]

    print("\n===================================")
    print("      ROCK PAPER SCISSORS GAME")
    print("===================================")
    print("Instructions:")
    print("1. Rock beats Scissors")
    print("2. Scissors beats Paper")
    print("3. Paper beats Rock")
    print("===================================")

    while True:
        print("\nChoose your option:")
        print("1. Rock")
        print("2. Paper")
        print("3. Scissors")

        user_input = input("\nEnter your choice (1/2/3): ").strip()

        if user_input not in ["1", "2", "3"]:
            print("Invalid choice! Please enter 1, 2, or 3.")
            continue

        user_choice = choices[int(user_input) - 1]
        computer_choice = random.choice(choices)

        print("\n-----------------------------------")
        print("Your choice      :", user_choice.capitalize())
        print("Computer choice  :", computer_choice.capitalize())

        if user_choice == computer_choice:
            print("\nResult: IT'S A TIE!")

        elif (
            (user_choice == "rock" and computer_choice == "scissors")
            or (user_choice == "scissors" and computer_choice == "paper")
            or (user_choice == "paper" and computer_choice == "rock")
        ):
            print("\nResult: CONGRATULATIONS! YOU WIN!")
            user_score += 1

        else:
            print("\nResult: COMPUTER WINS!")
            computer_score += 1

        print("-----------------------------------")
        print("Your Score     :", user_score)
        print("Computer Score :", computer_score)
        print("-----------------------------------")

        play_again = input("\nDo you want to play again? (yes/no): ").lower().strip()

        if play_again not in ["yes", "y"]:
            break

    print("\n===================================")
    print("           FINAL SCORE")
    print("===================================")
    print("Your Score     :", user_score)
    print("Computer Score :", computer_score)

    if user_score > computer_score:
        print("\nOverall Winner: YOU!")
    elif computer_score > user_score:
        print("\nOverall Winner: COMPUTER!")
    else:
        print("\nOverall Result: IT'S A DRAW!")

    print("\nThank you for playing!")
    print("===================================")


play_game()
