import turtle
turtle.bgcolor("black")
point = turtle.Turtle()
point.color("#ffe53f")
point.speed(100)
for i in range(100):
    point.forward(2 + 2*i)
    point.left(95)
turtle.done()