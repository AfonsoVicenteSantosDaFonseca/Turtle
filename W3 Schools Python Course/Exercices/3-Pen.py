import turtle

point1 = turtle.Turtle()
point1.forward(50) #foward 50 (visible)
point1.penup() #with penup(), the point doesn't make a line
point1.forward(50) #foward 50 (not visible)
point1.pendown() #with pendown(), the point can make a line again
point1.forward(50) #foward 50 (visible)

point2 = turtle.Turtle()
point2.pensize(20) #the size of the point/line is changed
point2.left(90) #90ª left
point2.forward(100) #foward 100

point3 = turtle.Turtle()
point3.backward(100) #backward 100
point3.hideturtle() #hides the arrow (after the move)
#point3.showturtle() shows it again but who wants that?

point4 = turtle.Turtle()
point4.hideturtle() #hides the arrow (before the move)
point4.right(90) #90ª right
point4.forward(100) #foward 100
for x in range(4): #square
    point4.forward(100) #foward 100
    point4.left(90) #90ª left

turtle.done()