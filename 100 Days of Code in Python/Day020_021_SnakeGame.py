#----------------------------------------Libraries---------------------------------------------------#
import turtle
from turtle import Turtle, Screen
import time
import random
#----------------------------------------Screen Setup------------------------------------------------#
screen = Screen()
screen.setup(height=500,width=800)      #Dimensions of the game screen
screen.bgcolor("black")                 #Background color of screen seet to black
screen.tracer(0)
turtle.title("Snake Game")
#----------------------------------------Snake-------------------------------------------------------#
class Snake:
    #Creating part of the snake and adding it to the body
    def __init__(self):
        self.snake_body = []
        for i in range(3):
            self.turn = False   #Flag to stop immediate keypresses so the snake does not turn into itself
            self.part = Turtle()
            self.part.penup()          
            self.part.color("white") #First color adds border, added in dev to distinct the parts will remove later
            self.part.shape("square")
            self.snake_body.append(self.part)
            self.part.speed(1)
            if i!=0:
                self.part.goto((self.snake_body[i-1].xcor()-20),y=0) #This moves all the snake parts so they dont overlap in the start
        self.head = self.snake_body[0]  #Creating a head for snake to check food, conditions, position, collisions,etc
    #Functions for event listeners
    def upwards(self):
        if self.turn:
            pass
        else:
            if self.head.heading() == 270:
                pass
            else:
                self.head.setheading(90)
                self.turn = True
    def downwards(self):
        if self.turn:
            pass
        else:
            if self.head.heading() == 90:
                pass
            else:
                self.head.setheading(270)
                self.turn = True
    def leftwards(self):
        if self.turn:
            pass
        else:
            if self.head.heading() == 0:
                pass
            else:
                self.head.setheading(180)
                self.turn = True
    def rightwards(self):
        if self.turn:
            pass
        else:
            if self.head.heading() == 180:
                pass
            else:
                self.head.setheading(0)
                self.turn = True
    #Function for all parts of snake to move
    def move(self):
            tox = self.head.xcor()  #The idea is that the first non head part goes to the previous position of head
            toy = self.head.ycor()
            vulcan.head.forward(20) #The x and y are recorded before head is move so that they become previous after head moves
            for parts in self.snake_body:
                currentx = parts.xcor() 
                currenty = parts.ycor()
                if parts!=self.head:
                    parts.goto(tox,toy)
                    tox = currentx
                    toy = currenty
            self.turn = False
    #Function to detect if food is eaten or not
    def foodEaten(self):
        tox = self.snake_body[-1].xcor()
        toy = self.snake_body[-1].ycor()
        self.part = Turtle()
        self.part.penup()
        self.part.goto(tox,toy)
        self.part.color("white")
        self.part.shape("square")
        self.snake_body.append(self.part)
        self.part.speed(1)
    #Collision Check
    def collision(self):
        if self.head.xcor() <=-390 or self.head.xcor() >=390 or self.head.ycor()<=-240 or self.head.ycor()>=240:
            return True
        for part in self.snake_body:
            if part==self.head:
                pass
            else:
                if self.head.distance(part.pos()) <=10:
                    return True
#----------------------------------------Food-------------------------------------------------------#
class Food:
    def __init__(self):
        self.food = Turtle()
        self.food.penup()
        self.food.color("blue")
        self.food.shape("circle")
def createFood():
    global berry
    berry = Food()
    x = random.randint(-380,380)
    y = random.randint(-230,230)
    berry.food.goto(x,y)
#----------------------------------------Scoreboard-----------------------------------------------------#
class Score:
    def __init__(self):
        try:
            with open("Python\\100 Days of Code\\SnakeGameHS.txt","r",encoding="utf-8") as hs_file:
                filehs = hs_file.read()
            self.highscore = int(filehs)
        except ValueError:
            self.highscore = 0
        self.score = 0
        self.writer = Turtle()
        self.writer.hideturtle()
        self.writer.penup()
        self.writer.goto(-25,200)
        self.writer.color("white")
        self.writer.write(f"Score : {self.score} High Score : {self.highscore}", align="center", font=("Arial", 15, "normal"))
    def updateScore(self):
        self.score+=1
        if self.score>self.highscore:
                    self.highscore = self.score
                    with open("Python\\100 Days of Code\\SnakeGameHS.txt","w",encoding="utf-8") as hs_file:
                                hs_file.write(str(self.highscore))
        self.writer.undo()
        self.writer.write(f"Score : {self.score} High Score : {self.highscore}", align="center", font=("Arial", 15, "normal"))
    def gameover(self):
        self.writer.undo()
        self.writer.write(f"Game over! final score : {self.score}", align="center", font=("Arial", 15, "normal"))
    
        
#----------------------------------------Gameplay-------------------------------------------------------#

vulcan = Snake()
MCEE = Score()
foodNeed = True
while(True):
    vulcan.move()
    if foodNeed:
        createFood()
        foodNeed = False
    if vulcan.head.distance(berry.food.pos())<=15:
        berry.food.goto(-1000,1000)
        vulcan.foodEaten()
        MCEE.updateScore()
        foodNeed = True
    if vulcan.collision():
        MCEE.gameover()
        break
    screen.update()
    time.sleep(0.09)
    screen.listen()
    screen.onkey(key="w",fun=vulcan.upwards)
    screen.onkey(key="a",fun=vulcan.leftwards)
    screen.onkey(key="s",fun=vulcan.downwards)
    screen.onkey(key="d",fun=vulcan.rightwards)

turtle.done()