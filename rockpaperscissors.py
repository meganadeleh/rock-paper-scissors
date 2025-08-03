import random

valid_inputs = {
    "rock": "r",
    "r": "r",
    "paper": "p",
    "p": "p",
    "scissors": "s",
    "scissor": "s",
    "s": "s"
}

you_won_count = 0
computer_won_count = 0
exit_game = False

while True:
    computer_choice = random.choice(["rock", "paper", "scissors"]).lower()
    print("Welcome to Rock, Paper, Scissors!")

    choice = ""
    while choice not in valid_inputs:
        choice = input("Rock, paper or scissors? (r, p or s): ").lower()
        if choice not in valid_inputs:
            print("Invalid choice.")

    choice = valid_inputs[choice]

    if choice == "r":
        print("You chose 🪨")
        if computer_choice == "scissors":
            print(f"Computer chose: ✂️")
            print("You win")
            you_won_count += 1
        elif computer_choice == "paper":
            print(f"Computer chose 📄")
            print("You lose")
            computer_won_count += 1
        elif computer_choice == "rock":
            print(f"Computer chose 🪨")
            print("Draw!")
    elif choice == "p":
        print("You chose 📄")
        if computer_choice == "rock":
            print(f"Computer chose 🪨")
            print("You win")
            you_won_count += 1
        elif computer_choice == "scissors":
            print(f"Computer chose: ✂️")
            print("You lose")
            computer_won_count += 1
        elif computer_choice == "paper":
            print(f"Computer chose 📄")
            print("Draw!")
    elif choice == "s":
        print("You chose ✂️")
        if computer_choice == "paper":
            print(f"Computer chose 📄")
            print("You win")
            you_won_count += 1
        elif computer_choice == "rock":
            print(f"Computer chose 🪨")
            print("You lose")
            computer_won_count += 1
        elif computer_choice == "scissors":
            print(f"Computer chose: ✂️")
            print("Draw!")

    while True:
        to_continue = input("Continue? (y/n): ").lower()
        if to_continue in ["y", "yes"]:
            break
        elif to_continue in ["n", "no"]:
            print(f"You won {you_won_count} times.")
            print(f"The computer won {computer_won_count} times.")

            if you_won_count > computer_won_count:
                print(f"You are the overall winner!")
            elif you_won_count < computer_won_count:
                print("Computer is the overall winner!")
            else:
                print("It’s a draw overall!")
            exit_game = True
            break
        else:
            print("Invalid choice.")
    if exit_game:
        break







