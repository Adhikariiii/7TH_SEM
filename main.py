import random

def get_choicses():
    player_choice = input("Enter Your choice: (rock paper scissors)")
    options = ["rock", "paper","scissors"]
    computer_choice = random.choice(options)
    choice = {"player": player_choice, "computer":computer_choice}
    return choice

def check_winner(player, computer):
    print(f"you chose {player} and computer chose {computer} ")
    if player == computer:
         return print ("you both chose the same elemet so the game becomes a tie")
    elif player == "scissor":
        if computer == "rock":
              print("sorry you lost with computer")
        else:
             return print("Congratulations on Winning the game")
    elif player == "rock":
        if computer == "paper":
              print("sorry you lost with computer")
        else:
             return print("Congratulations on Winning the game")
    elif player == "paper":
        if computer == "rock":
              print("Congratulations on Winning the game")
        else:
             return print("sorry you lost with computer")
        
choices = get_choicses()
result = check_winner(choices["player"], choices["computer"])
