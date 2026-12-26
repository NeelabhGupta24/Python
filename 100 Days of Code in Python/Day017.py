#--------Libraries--------#
import requests
#----------Code-----------#
no_questions = int(input("How many questions do you want?\n"))
difficulty = input("Difficulty (Easy, Medium or Hard)\n").lower()
#API
api_url = f"https://opentdb.com/api.php?amount={no_questions}&difficulty={difficulty}&type=boolean"
questions = requests.get(url=api_url).json()
#Converting questions from json to dictionary
data = dict(questions)
#Questions Loop
score = 0
question_counter = 0
for i in range(no_questions):
    question = data["results"][question_counter]["question"]
    correct_ans = data["results"][question_counter]["correct_answer"]
    question_counter += 1
    guess = input(f"{question_counter}. {question}\n")
    if guess.title() == correct_ans:
        score+=1
        print(f"Correct, your score is {score}/{question_counter}")
    else:
        print(f"Incorrect, your score is {score}/{question_counter}")
print("Game Over!, your final score is {score}/{question_counter}")