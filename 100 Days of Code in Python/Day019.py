#-----------------------------------------------------------------Libraries----------------------------------------------------------------#
import turtle
from turtle import Screen, Turtle
import random
#-------------------------------------------------Event Listeners & Higher order functions-------------------------------------------------#
'''
polnareff = Turtle()
screen = Screen()
#Event Listeners are functions that allow python to listen to keys and peform certain operations based on those keystrokes
screen.listen() #Method for screen to start listening to keystrokes

def moveForward():
    polnareff.forward(30)
screen.onkey(fun=moveForward,key="space") 
# Note : when we pass a function in another function we dont add paranthesis since we are not calling the function

# Higher order functions are those in which other functions can be passed
'''
'''
polnareff = Turtle()
screen = Screen()
screen.listen() 
def moveForward():
    polnareff.forward(20)
def moveBackward():
    polnareff.backward(20)
def rotateClockwise():
    polnareff.right(20)
def rotateCounterClockwise():
    polnareff.left(20)
def clearScr():
    polnareff.reset()
screen.onkeypress(fun=moveForward,key="w")
screen.onkeypress(fun=moveBackward,key="s")
screen.onkeypress(fun=rotateClockwise,key="d")
screen.onkeypress(fun=rotateCounterClockwise,key="a")
screen.onkey(fun=clearScr,key="c")

'''

#----------------------------------------------------------------Turtle Race---------------------------------------------------------------#

screen = Screen()
screen.setup(width=500,height=400)
bet = screen.textinput(title="Gambling Time!",prompt="Place your bets ladies ang gentlemen")
winner = ""
y = -90
colours = ['red','yellow','green','blue','purple','orange','brown']
turtles = []
for index in range (0,7):
    polnareff = Turtle(shape="turtle")
    polnareff.color(colours[index])
    polnareff.penup()
    polnareff.goto(-230,y)
    turtles.append(polnareff)
    y+=30
race = True
while race:
    for i in range(0,7):
        turtles[i].forward(random.randint(0,10))
        if turtles[i].xcor()>=230:
            race = False
            winner = turtles[i].color()[0]
            break
if winner==bet:
    print("You Won")
else:
    print("You Lost")

turtle.done()