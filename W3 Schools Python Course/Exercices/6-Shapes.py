import turtle

def poligon(point, size, sides): #poligon func
    for x in range(sides):
        point.forward(size) 
        point.left(360/sides)

point1 = turtle.Turtle()
point1.speed(0) #max speed
poligon(point1, 100, 3) #triangle 100 px 
poligon(point1, 100, 4) #square   100 px 
poligon(point1, 100, 5) #pentagon 100 px 
poligon(point1, 100, 6) #hexagon  100 px 
poligon(point1, 100, 7) #poligon  100 px 
poligon(point1, 100, 8) #poligon  100 px
poligon(point1, 100, 9) #poligon  100 px

point2 = turtle.Turtle()
point2.speed(0) #max speed
point2.penup()
point2.goto(-100, -100) #(-100, -100) not visible
point2.pendown()

point2.circle(25, 90) #quarter of a circle
point2.goto(-100, -100) #start position
point2.circle(50, 180) #half of a circle
point2.goto(-100, -100) #start position
point2.circle(75, 270) #3 quarters of a circle
point2.goto(-100, -100) #start position
point2.circle(100) #full circle

turtle.done()