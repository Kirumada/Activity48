import turtle

t = turtle.Turtle()
t.speed(3)

# Background color
turtle.bgcolor("lightblue")

# Triangle
t.color("red")
t.begin_fill()
for i in range(3):
    t.forward(100)
    t.left(120)
t.end_fill()

t.penup()
t.forward(150)
t.pendown()

# Rectangle
t.color("green")
t.begin_fill()
for i in range(2):
    t.forward(120)
    t.left(90)
    t.forward(60)
    t.left(90)
t.end_fill()

t.penup()
t.forward(180)
t.pendown()

# Hexagon
t.color("purple")
t.begin_fill()
for i in range(6):
    t.forward(70)
    t.left(60)
t.end_fill()

turtle.done()
