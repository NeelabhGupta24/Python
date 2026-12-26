#----------------------------------------Libraries----------------------------------------#
import turtle
from turtle import Turtle,Screen
import random
#------------------------------------------Code------------------------------------------#
tappu = Turtle()
screen = Screen()
tappu.shape("turtle")
tappu.color("green")
angles = (90,180,270,360)
screen.colormode(255)
'''
for walk in range(4):
    tappu.forward(100)
    tappu.right(90)
'''
'''
tappu.penup()
tappu.goto(-250,0)
tappu.pendown()
for walk in range(50):
    tappu.forward(5)
    tappu.penup()
    tappu.forward(5)
    tappu.pendown()
'''
'''
for walk in range(3,10):
    for shape in range(walk):
        angle = 360/walk
        tappu.forward(50)
        tappu.right(angle=angle)
'''
'''
screen.colormode(255)
for i in range(50):
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    colors = (r,g,b)
    tappu.color(colors)
    tappu.right(random.choice(angles))
    tappu.speed(random.randint(1,10))
    tappu.pensize(random.randint(2,20))
    tappu.forward(random.randint(30,100))
'''
#Hirst Painting
tappu.penup()
tappu.speed(10)
tappu.goto(-300,300)
row = 1
for i in range(30):
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        colors = (r,g,b)  
        tappu.dot(10,colors)
        tappu.forward(20)
for j in range(30):
    tappu.setheading(270)
    tappu.forward(20)
    if(row%2==0):
        tappu.setheading(0)
        tappu.forward(20)
    else:
        tappu.setheading(180)
        tappu.forward(20)
    for i in range(30):
        r = random.randint(0,255)
        g = random.randint(0,255)
        b = random.randint(0,255)
        colors = (r,g,b)  
        tappu.dot(10,colors)
        tappu.forward(20)
    row+=1

turtle.done()