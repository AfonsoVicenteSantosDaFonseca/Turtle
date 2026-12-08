import turtle

point1 = turtle.Turtle() 
action1 = turtle.Screen() #creates the window (normally comes with the turtle)

def right(): #move the arrow func
    point1.setheading(0)
    point1.forward(25)

def up(): #move the arrow func
    point1.setheading(90)
    point1.forward(25)

def left(): #move the arrow func
    point1.setheading(180)
    point1.forward(25)

def down(): #move the arrow func
    point1.setheading(270)
    point1.forward(25)


action1.onkey(right, "d") #links the key("d") to the function(right())
action1.onkey(up, "w") #links "w" to up()
action1.onkey(left, "a") #links "a" to left()
action1.onkey(down, "s") #links "s" to down()
action1.listen() #makes the window understand

point2 = turtle.Turtle()
action2 = turtle.Screen()

def draw_dot(x, y): #creating a dot
    point2.penup()
    point2.goto(x, y)
    point2.dot(20, "red")

action2.onclick(draw_dot) #on click, does the draw_dot() func, with x,y already done
action2.listen() #makes the window understand

turtle.done()