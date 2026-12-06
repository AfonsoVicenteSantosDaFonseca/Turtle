import turtle

point1 = turtle.Turtle()
action1 = turtle.Screen()

def move():
    point1.left(5)
    point1.forward(10)
    action1.ontimer(move, 50) #every 50 miliseconds, the fu

move()

point2 = turtle.Turtle()
action2 = turtle.Screen()

action2.tracer(0) #stops the animations

for i in range(8): #do a line and change direction
    point2.forward(100)
    point2.backward(100)
    point2.left(45)

action2.update() #updates the animation, so it shows everything at once

turtle.done()