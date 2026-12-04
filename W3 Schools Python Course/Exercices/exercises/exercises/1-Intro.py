import turtle

point1 = turtle.Turtle() #creates a point (that comes with a window implemented if ther isn't one)
point1.forward(100) #moves 100 pixels in the direction the arrow is facing

point2 = turtle.Turtle() #crates a second point
point2.shape("turtle") #makes the point have a turtle shape
point2.forward(50) #moves 50 pixels in the direction the arrow is facing

turtle.done() #makes the window continue to exist after the task is done