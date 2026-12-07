import turtle
import random

action1 = turtle.Screen() #screen
turtle.bgcolor("black") #changws background to black
#point1 = turtle.Turtle() #first animation
#point2 = turtle.Turtle() #second animation
#point3 = turtle.Turtle() #eraser

def eraser():
    point = turtle.Turtle() #eraser
    point.hideturtle()
    point.dot(1725, "black")

def animation_1(): #coração
    point = turtle.Turtle() #first animation
    point.color("#a00101")
    point.hideturtle()
    point.forward(100)

def animation_2():
    point = turtle.Turtle() #second animation
    point.color("#015ea0")
    point.hideturtle()
    point.backward(100)

def doing_first_animation():
    eraser()
    animation_1()

def doing_second_animation():
    eraser()
    animation_2()

action1.onkey(doing_first_animation, "1")
action1.onkey(doing_second_animation, "2")

def caule_flor():
    point = turtle.Turtle()
    point.hideturtle()
    point.color("#00b658")
    point.speed(0)
    point.pensize(2)

    glow = turtle.Turtle()
    glow.hideturtle()
    glow.color("#007e3d")
    glow.speed(0)
    glow.pensize(5)
    
    for x in range(30):
        point.penup()
        glow.penup()
        
        goto = random.randint(0,10) - 5
        arc = random.randint(0,3) - 1.5
        size = random.randint(0,50) - 25

        glow.goto((-50 - goto),(-300 - goto))
        glow.pendown()
        glow.setheading(60 - arc)
        glow.circle((650 - size), (35))

        point.goto((-50 - goto),(-300 - goto))
        point.pendown()
        point.setheading(60 - arc)
        point.circle((650 - size), (35))



def animation_flor():
    caule_flor()

def doing_third_animation():
    eraser()
    animation_flor()

action1.onkey(doing_third_animation, "3")

action1.listen()
turtle.done()