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
franklin.fillcolor('brown')

franklin.penup() 
franklin.goto(-20,-100)
franklin.setheading(0)
franklin.pendown()

franklin.begin_fill()
franklin.right(90)
franklin.forward(50)
franklin.left(90)
franklin.forward(30)
franklin.left(90)
franklin.forward(50)
franklin.left(90)
franklin.forward(30)
franklin.end_fill()



franklin.fillcolor('green')

franklin.penup() 
franklin.goto(0,-100)
franklin.setheading(0)
franklin.pendown() 

franklin.begin_fill()
franklin.backward(50)
franklin.forward(100)
franklin.left(120)
franklin.forward(100)
franklin.left(120)
franklin.forward(100)
franklin.end_fill()


franklin.penup() 
franklin.goto(0,-50)
franklin.setheading(0)
franklin.pendown() 

franklin.begin_fill()
franklin.backward(40)
franklin.forward(80)
franklin.left(120)
franklin.forward(80)
franklin.left(120)
franklin.forward(80)
franklin.end_fill()

franklin.penup() 
franklin.goto(0,0)
franklin.setheading(0)
franklin.pendown() 

franklin.begin_fill()
franklin.backward(30)
franklin.forward(60)
franklin.left(120)
franklin.forward(60)
franklin.left(120)
franklin.forward(60)
franklin.end_fill()
