import turtle
import random

screen = turtle.Screen()
turtle. bgcolor("black")

point1 = turtle.Turtle()
point1.hideturtle()
point1.color("#00dfdf")
point1.speed(0)

for x in range(5):
    pos_x = random.randint(-5, 5)
    pos_y = random.randint(-5, 5)

    point1.penup()
    point1.goto(50 * pos_x, 50 * pos_y)
    point1.setheading(0)
    point1.pendown()
    for y in range(20):
        point1.forward(5 + 5*y)
        point1.left(95)

point1.penup()
point1.goto(0, 0)
point1.pendown()
point1.setheading(0)

for x in range(60):
    point1.forward(3 + 3*x)
    point1.left(20)

point1.penup()
point1.goto(0, 0)
point1.pendown()
point1.setheading(0)
point1.left(180)

for x in range(60):
    point1.forward(3 + 3*x)
    point1.left(20)

def dot_rainbow(x, y):
    point1.penup()
    point1.speed(0)
    point1.goto(x, y)
    point1.dot(5, "red")
    point1.dot(10, "orange")
    point1.dot(15, "yellow")
    point1.dot(20, "green")
    point1.dot(25, "blue")
    point1.dot(30, "purple")

screen.onclick(dot_rainbow)

screen.listen()
turtle.done()