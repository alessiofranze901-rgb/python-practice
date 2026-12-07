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
print(f'franklin\'s speed: {franklin.speed()}')
franklin.speed(1)
print(f'franklin\'s speed: {franklin.speed()}')
print(f'franklin\'s position: {franklin.pos()}')
print(f'franklin\'s fill colour: {franklin.color()}')
print(f'franklin\'s pen size: {franklin.pensize()}')
franklin.shape('turtle')
franklin.fillcolor('green')
franklin.pensize(5)

franklin.begin_fill()
franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)
franklin.end_fill()

franklin.penup()
franklin.goto(-60, 60)
franklin.setheading(0)
franklin.pendown()

franklin.fillcolor('red')
franklin.begin_fill()
franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)
franklin.end_fill()