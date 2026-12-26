#----------------------------------------Libraries---------------------------------------------------#
import turtle
from turtle import Turtle, Screen
import time
#----------------------------------------Screen Setup------------------------------------------------#
screen = Screen()
screen.setup(height=500,width=800)      #Dimensions of the game screen
screen.bgcolor("black")                 #Background color of screen seet to black
screen.tracer(0)
turtle.title("Pong Game")
#----------------------------------------Paddles-----------------------------------------------------#
class Paddle():
    def __init__(self):
        self.pad = Turtle()
        self.pad.penup()
        self.pad.color("White")
        self.pad.shape("square")
        self.pad.setheading(90)
        self.pad.shapesize(stretch_wid=1,stretch_len=3)
    def moveup(self):
        self.pad.forward(20)
    def movedown(self):
        self.pad.backward(20)
#----------------------------------------Ball--------------------------------------------------------#
class Ball:
    def __init__(self):
        self.ball = Turtle()
        self.ball.penup()
        self.ball.color("white")
        self.ball.shape("square")
        self.move_in_x = 10
        self.move_in_y = 10
    def move(self):
        self.ball.goto(self.ball.xcor() + self.move_in_x,self.ball.ycor()+self.move_in_y)
        if self.ball.ycor()>=240:
            self.move_in_y = -10
        if self.ball.ycor()<=-240:
            self.move_in_y = 10
    def bounce(self,paddle):
        if abs(paddle.xcor() - self.ball.xcor()) <= 15 and abs(paddle.ycor() - self.ball.ycor()) <= 30:
            self.move_in_x = -self.move_in_x
            return True
        else:
            return False
    def pointfor(self):
        if self.ball.xcor() >= 400:
            self.ball.goto(0,0)
            self.move_in_x = -self.move_in_x
            return "left"
        elif self.ball.xcor() <= - 400:
            self.ball.goto(0,0)
            self.move_in_x = -self.move_in_x
            return "right"
        else:
            return False
#---------------------------------------ScoreBoard---------------------------------------------------#        
class Score():
    def __init__(self,side):
        self.score = 0
        self.writer = Turtle()
        self.writer.penup()
        self.writer.hideturtle()
        self.writer.color("white")
        if side=="left":
            self.writer.goto(-50,200)
            self.writer.write(f"{self.score}", align="center", font=("Arial", 30, "normal"))
        elif side=="right":
            self.writer.goto(50,200)
            self.writer.write(f"{self.score}", align="center", font=("Arial", 30, "normal"))
    def update(self):
        self.score +=1
        self.writer.undo()
        self.writer.write(f"{self.score}", align="center", font=("Arial", 30, "normal"))

#----------------------------------------Gameplay----------------------------------------------------#
leftPaddle = Paddle()
rightPaddle = Paddle()
leftPaddle.pad.setx(-390)
rightPaddle.pad.setx(380)
ball = Ball()
right_score = Score("right")
left_score = Score("left")
max = turtle.numinput("Max points","Enter Maximum number of points for the game")
while True:
    ball.move()
    ball.bounce(rightPaddle.pad)
    ball.bounce(leftPaddle.pad)
    point = ball.pointfor()
    if point == "left":
        left_score.update()
    if point == "right":
        right_score.update()
    if left_score.score == max:
        left_score.writer.goto(0,0)
        left_score.writer.write(f"Game Over!, left won!", align="center", font=("Arial", 30, "normal"))
        break
    if right_score.score == max:
            right_score.writer.goto(0,0)
            right_score.writer.write(f"Game Over!, right won!", align="center", font=("Arial", 30, "normal"))
            break
    time.sleep(0.05)
    screen.update()
    screen.listen()
    screen.onkeypress(fun=leftPaddle.moveup,key="w")
    screen.onkeypress(fun=leftPaddle.movedown,key="s")
    screen.onkeypress(fun=rightPaddle.moveup,key="Up")
    screen.onkeypress(fun=rightPaddle.movedown,key="Down")
    
turtle.done()