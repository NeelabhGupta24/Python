#----------------------------------------Libraries---------------------------------------------------#
import turtle
from turtle import Turtle, Screen
import time
import random
#----------------------------------------Screen Setup------------------------------------------------#
screen = Screen()
screen.setup(height=600,width=800)      #Dimensions of the game screen
screen.tracer(0)
screen.colormode(255)
turtle.title("Turtle Crossing")
#----------------------------------------Obstacles---------------------------------------------------#
class Obstacle:
    def __init__(self,ypos):        #Each obstacle object will correspond to a single row of obstacles at ypos = y coordinate
        self.obstacles_list = []
        for i in range(0,7):        #Total 7 obstacles in each row
            self.box = Turtle()
            self.box.penup()
            self.box.shape("square")
            self.box.setheading(180)
            r = random.randint(0,255)
            g = random.randint(0,255)
            b = random.randint(0,255)
            self.box.color(r,g,b)
            self.box.forward(100)
            self.box.shapesize(stretch_len=5,stretch_wid=2) #Makes the dimension of obstacle 100X40 pixels
            x = 430 + (200*i) + random.choice([80,100,120,140]) #Calculates the initial position of each object and a buffer between each 
            #                                                    obstacle 200, is taken initial buffer to avoid overlapping between the 
            #                                                    obstacles because of absolute positioning not relative to each other
            self.box.goto(x,ypos)
            self.obstacles_list.append(self.box)
    def move(self,ypos):
        for i in self.obstacles_list:
            i.forward(20)
            if(i.xcor()<=-430):
                x = self.obstacles_list[self.obstacles_list.index(i) - 1].xcor() + 160 + random.choice([80,100,120,140]) 
                #This time buffer can be taken 160 because position is relative (100 between two centeres + 60 min gap)                                                                                             
                i.goto(x,ypos)
                r = random.randint(0,255)
                g = random.randint(0,255)
                b = random.randint(0,254)
                i.color(r,g,b)
    def collide(self,guy):
        for i in self.obstacles_list:
            if abs(guy.guy.xcor() - i.xcor()) < 65 and abs(guy.guy.ycor() - i.ycor()) < 35: 
                return True
#----------------------------------------Turtle------------------------------------------------------#
class Crosser:
    def __init__(self):
        self.guy = Turtle()
        self.guy.penup()
        self.guy.shape("turtle")
        self.guy.color("green")
        self.guy.setheading(90)
        self.guy.goto(0,-270)
        self.guy.shapesize(stretch_len=1.5,stretch_wid=1.5)
    def crossup(self):
        self.guy.forward(15)
    def crossdown(self):
            self.guy.backward(15)
#----------------------------------------Gameplay----------------------------------------------------#
list_obstacles_all = []
for i in range(0,5):    #5 total rows
    car = Obstacle(-200 + (i*100))  #Rows span from -200 to 200 with gap of 100 between each
    list_obstacles_all.append(car)
jatt = Crosser()
gameon = True
while gameon:
    for cars in list_obstacles_all:
        cars.move(-200 + (list_obstacles_all.index(cars)*100))
        if jatt.guy.ycor()>=230:    #Game win
            gameon = False
        if cars.collide(jatt):  #Game lost
            gameon = False
            break
    time.sleep(0.1)
    screen.update()
    screen.listen()
    screen.onkeypress(fun=jatt.crossup,key="w")
    screen.onkeypress(fun=jatt.crossdown,key="s")

turtle.done()
#Note : a game win and title can be added with turtle.write, not done rn because i am tired 