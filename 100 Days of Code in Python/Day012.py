#----------Libraries-----------#
import random
#-------------Code-------------#
number = random.randint(1,100)  # Choosing the Number
#Deciding Difficulty
difficulty = input("Easy or hard ?\n").lower() #Lower is used for the ease of comparision in if else statement
turns = 0
if difficulty=='easy':
    turns = 7 # Gauranteed win using binary search (choosing midpoint of each set)
else:
    turns = 5 
# Creating the guess loop
print(f'''Welcome to the number guessing game\nEnter a number between 1 and 100\nYou Have {turns} turns''')
while turns!=0:
    guess = int(input("> "))
    turns -=1   
    if guess>number:
        print('''Too High\nGuess Again''')
    elif guess<number:
        print('''Too Low\nGuess Again''')
    else:
        print(f"You Guessed the number!, it was {number}")
        break
    if turns==0:
        print(f"You ran out of turns, the number was {number}")
