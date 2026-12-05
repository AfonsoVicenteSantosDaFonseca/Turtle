import turtle

#by now i think you know what i'm doing, so i'm not describing the simple functions

point1 = turtle.Turtle()
point1.begin_fill() #to start a fill area
for x in range(4):
    point1.forward(100)
    point1.left(90)
point1.end_fill() #to end a fill area

point2 = turtle.Turtle()
point2.left(90)
point2.begin_fill() #starting the fill
for x in range(4):
    point2.forward(100)
    point2.left(90)
    if x == 1: #ending the in half of the square
        point2.end_fill()

point3 = turtle.Turtle()
point3.left(180)
point3.fillcolor("#04AA6D") #choosing the fill color
point3.begin_fill() #to start a fill area
for x in range(4):
    point3.forward(100)
    point3.left(90)
point3.end_fill() #to end a fill area

point4 = turtle.Turtle()
point4.pencolor("red") #choosing the line color
point4.left(270)
point4.fillcolor("#1265D9") #choosing the fill color
point4.begin_fill() #to start a fill area
for x in range(4):
    point4.forward(100)
    point4.left(90)
point4.end_fill() #to end a fill area

point5 = turtle.Turtle()
point5.goto(150, 150)
point5.dot(20, "#D91279")#create a dot where the point is at

turtle.done()