import turtle

point1 = turtle.Turtle()
point1.forward(100) #moves 100 pixels in the direction the point is facing
point1.backward(150) #moves 100 pixels to the opposite direction the point is facing



point2 = turtle.Turtle()
point2.forward(100) #move 100 pixels 
point2.right(90) #turn 90 degrees to the right
point2.forward(100) #move 100 pixels
point2.left(90) #turn 90 degrees to the left
point2.forward(100) #move 100 pixels



point3 = turtle.Turtle()

#getting the point out of the other lines
point3.left(45)
point3.forward(50)
point3.right(45)

#making a square
for x in range(4):
    point3.forward(100) #move 100 pixels
    point3.left(90) #turn 90 degrees to the left



point4 = turtle.Turtle()

#getting the point out of the other points way
point4.backward(150)
point4.left(45)
point4.backward(50)
point4.right(45)

#making 1 square
for x in range(4):
    point4.forward(100) #move 100 pixels
    point4.left(90) #turn 90 degrees to the left
    point4.speed(2 - x*0.5) #slowing the point down with speed()

turtle.done()