import turtle
import random

def move_up():
    turtle.setheading(90)
    turtle.forward(10)


def move_down():
    turtle.setheading(270)
    turtle.forward(10)


def move_left():
    turtle.setheading(180)
    turtle.forward(10)


def move_right():
    turtle.setheading(0)
    turtle.forward(10)


def toggle():
    if turtle.isdown():
        turtle.pu()
    else:
        turtle.pd()

def rand_pen_pos():
    turtle.pu()
    turtle.goto(random.randint(0,300),random.randint(0,300))
    turtle.pd()


def red():
    turtle.color("red")

def turtle_toggle():
    if turtle.shape() == "turtle":
        turtle.shape("classic")
    else:
        turtle.shape("turtle")

def width_pen():
    turtle.width(6)

def bg_color():
    turtle.bgcolor("#262626")
    
def undo():
    if turtle.color == "black":
        turtle.color("white")
    else:
        turtle.color("black")

def shape():
    for i in range(150):
        turtle.circle(i^3 - 3 * int(i)^2 - 5,10)

def main():
    
    screen = turtle.Screen()
    turtle.color("black")
    screen.onkey(move_up, "w")
    screen.onkey(move_down, "s")
    screen.onkey(move_left, "a")
    screen.onkey(move_right, "d")



    screen.onkey(rand_pen_pos, "u")
    screen.onkey(undo, "p")
    screen.onkey(red, "q")
    screen.onkey(width_pen, "t")
    screen.onkey(bg_color, "c")
    screen.onkey(toggle, "h")
    screen.onkey(turtle_toggle, "v")
    screen.onkey(shape, "m")


    screen.listen()
    screen.mainloop()


if __name__ == "__main__":
    main()
