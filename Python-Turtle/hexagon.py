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

franklin.penup()
franklin.goto(0, 100)
franklin.pendown()

franklin.setheading(330)

for i in range(6):
    franklin.forward(100)
    franklin.right(60)