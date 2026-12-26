#----------RPS----------#
#------Libraries-----#
import random
#-----Code------#
choices = ["rock","paper","scissors"]
bot_choice = random.choice(choices)
player_choice = input("Rock...\nPaper...\nScissors....\nGO!\n")
player_choice = player_choice.lower()
if player_choice not in choices:
    print("Enter rock paper or scissors only")
else:
    if player_choice==bot_choice:
        print("It's a Draw!")
    else:
        if player_choice=="rock":
            if bot_choice=="scissors":
                print("Player Wins!")
            else:
                print("Bot Wins!")
        elif player_choice=="paper":
            if bot_choice=="rock":
                print("Player Wins!")
            else:
                print("Bot Wins!")
        else :
            if bot_choice=="paper":
                print("Player Wins!")
            else:
                print("Bot Wins!")