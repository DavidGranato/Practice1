from turtle import Turtle, Screen






def star(turtle, x, y):
    turtle.penup()
    turtle.goto(x, y)
    turtle.pendown()

    for _ in range(5):
        turtle.forward(100)
        turtle.right(144)


def ustol(t, sides, x,y):
    t.pu()
    t.goto(x,y)
    t.pd()
    for _ in range(sides):
        for _ in range(int(360/sides)):
            t.forward(2)
            t.right(3)
        
        t.left(int(360/sides)*2)


def corvette(turtle, x, y):
    """Draw a Corvette side profile centered near (x, y)."""
    def polygon(points, fill, outline="#262626"):
        turtle.penup()
        turtle.goto(x + points[0][0], y + points[0][1])
        turtle.color(outline, fill)
        turtle.pensize(2)
        turtle.pendown()
        turtle.begin_fill()
        for px, py in points[1:] + points[:1]:
            turtle.goto(x + px, y + py)
        turtle.end_fill()
        turtle.penup()

    def line(points, color="#821321", width=2):
        turtle.penup()
        turtle.goto(x + points[0][0], y + points[0][1])
        turtle.pencolor(color)
        turtle.pensize(width)
        turtle.pendown()
        for px, py in points[1:]:
            turtle.goto(x + px, y + py)
        turtle.penup()

    def circle(cx, cy, radius, fill, outline="#262626"):
        turtle.penup()
        turtle.goto(x + cx, y + cy - radius)
        turtle.setheading(0)
        turtle.color(outline, fill)
        turtle.pensize(2)
        turtle.pendown()
        turtle.begin_fill()
        turtle.circle(radius)
        turtle.end_fill()
        turtle.penup()

    # Low body, sloping roof, and a long hood.
    polygon([
        (-280, -20), (-276, 23), (-245, 36), (-194, 42),
        (-128, 91), (-47, 96), (27, 49), (153, 37),
        (240, 20), (285, 1), (293, -14), (272, -37),
        (-265, -37),
    ], "#d91f2d")

    # Windows and the pillar between them.
    polygon([
        (-168, 43), (-121, 83), (-53, 87), (10, 47),
    ], "#89bed3")
    line([(-111, 45), (-107, 84)], "#262626", 5)
    line([(-47, 96), (27, 49)])

    # Door, handle, sculpted side panel, and fender vent.
    line([(-111, 42), (-114, 0), (-87, -23), (93, -23), (111, 30)])
    line([(-249, 14), (-75, 13), (65, 3), (146, 18)])
    line([(-67, 33), (-44, 33)], "#262626", 3)
    line([(30, 45), (154, 33), (250, 14)])
    polygon([(111, 31), (143, 27), (130, -5), (111, -8)], "#262626")
    line([(117, 22), (134, 20)], "#888888")
    line([(116, 13), (131, 11)], "#888888")
    polygon([(-129, -28), (133, -28), (139, -38), (-136, -38)], "#262626")

    # Headlight, rear light, grille, and side mirror.
    polygon([(237, 20), (283, 2), (252, 3), (223, 17)], "#fff4c2")
    polygon([(-279, 21), (-264, 24), (-261, 10), (-278, 8)], "#ff7043")
    polygon([(257, -15), (289, -13), (274, -29), (249, -29)], "#262626")
    polygon([(2, 49), (21, 54), (31, 49), (25, 41), (8, 42)], "#d91f2d")

    # Tires, silver rims, spokes, and wheel hubs.
    for wheel_x in (-185, 185):
        circle(wheel_x, -30, 47, "#78111c")
        circle(wheel_x, -30, 42, "#202126")
        circle(wheel_x, -30, 28, "#d9dee3")
        for angle in range(0, 360, 60):
            turtle.penup()
            turtle.goto(x + wheel_x, y - 30)
            turtle.setheading(angle)
            turtle.pencolor("#69727a")
            turtle.pensize(4)
            turtle.pendown()
            turtle.forward(25)
        circle(wheel_x, -30, 7, "#69727a")

    turtle.goto(x - 72, y - 13)
    turtle.pencolor("#262626")
    turtle.write("CORVETTE", font=("Arial", 10, "bold"))
    turtle.pensize(1)
    turtle.setheading(0)
    turtle.hideturtle()


def main():
    timmy = Turtle()
    timmy.shape("turtle")
    timmy.speed(1000)
    my_screen = Screen()


    corvette(timmy, 0, 0)
    corvette(timmy, 0, 200)

    my_screen.exitonclick()

if __name__ == '__main__':
    main()
