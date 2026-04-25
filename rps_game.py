import random

def play_rps():
    choices = ["stone","paper","scissors"]
    user_choice = input("Enter stone,paper,scissors:").lower()

    if user_choice not in choices:
        print("Invalid input")
        return
    computer_choice = random.choice(choices)
    print("computer chose:",computer_choice)

    if user_choice == computer_choice:
        print("Result: Draw")
    elif (user_choice == "stone" and computer_choice == "scissors") or \
         (user_choice == "paper" and computer_choice == "stone") or \
         (user_choice == "scissors" and computer_choice == "paper"): 
          print("Result: You win!")
    else:
         print("Result: Computer wins!")
          