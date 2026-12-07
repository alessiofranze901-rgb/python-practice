import turtle

# Create the screen (the window the turtle draws in). Do not modify.
screen = turtle.Screen() 


# --- Setup code. Do not modify. ---
# Turtle draws inside a regular window. The two following lines
# find that window and make it stay on top of Thonny, so you can
# watch your drawing without it hiding behind other windows.
root = screen.getcanvas().winfo_toplevel()   # get the turtle window
root.attributes("-topmost", True)            # keep it in front
# --- End of setup code ---

# --- Enter your code here ---
franklin = turtle.Turtle()

franklin.pencolor('green')
franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)

franklin.penup()
franklin.goto(-60, 60)
franklin.setheading(0)
franklin.pendown()

franklin.pencolor('red')
franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)

franklin.penup()
franklin.goto(-120, 120)
franklin.setheading(0)
franklin.pendown()

franklin.pencolor('yellow')
franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)

franklin.penup()
franklin.goto(-180, 180)
franklin.setheading(0)
franklin.pendown()

franklin.pencolor('purple')
franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)