import turtle

point1 = turtle.Turtle() #creates a point (that comes with a window implemented if ther isn't one)
point1.forward(100) #creates a line from (0,0) to (100,0)

point2 = turtle.Turtle() #crates a second point
point2.shape("turtle") #makes the point have a turtle shape
point2.forward(50) #(0,0) to (0,50)

turtle.done() #makes the window continue to exist after the task is done