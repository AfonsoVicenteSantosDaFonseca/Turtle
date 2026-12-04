import turtle

point1 = turtle.Turtle()
#pencolor() changes color with the same tags from HTML
point1.pencolor("red") #chages color to red
point1.forward(100) #foward 100

point2 = turtle.Turtle()
point2.pencolor("blue") #changes to blue
point2.goto(50, 50) #(50, 50)
point2.pencolor("purple") #changes to purple
point2.forward(100) #foward 100
point2.pencolor("green") #changes to green
point2.forward(100) #forward 100

point3 = turtle.Turtle()
point3.pencolor("#04AA6D") #green
point3.goto(-50, -50) #(-50,-50)

turtle.bgcolor("black") #changws background to black

turtle.done()