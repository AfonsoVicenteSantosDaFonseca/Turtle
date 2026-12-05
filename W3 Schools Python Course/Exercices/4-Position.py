import turtle

point1 = turtle.Turtle()
#goto() makes the point go to the coordenates in the "()"
point1.goto(-80, -50) #go to coordenates (-80,-50)

point2 = turtle.Turtle()
point2.goto(100,0) #(100,0)
point2.goto(50,85) #(50,75)
point2.goto(0,0) #(0,0) start

point3 = turtle.Turtle()
point3.penup() #point3 not visible
point3.goto(-50, 180) #(-50, 180) (not visible)
point3.pendown() #visible
point3.forward(100) #foward 100

point4 = turtle.Turtle()
point4.forward(200) #foward 200
point4.left(90) #left 90
point4.forward(100) #foward 200
point4.setheading(270) #rotates to 270º, independent of where it was facing 
point4.forward(200) #foward 200

turtle.done()