import turtle
turtle.Screen().bgcolor("light pink")
turtle.Screen().setup(1000,1000)
pen = turtle.Turtle()
size = 0
while True:
    for i in range(6):
        pen.forward(size)
        size += 4
        pen.left(60)