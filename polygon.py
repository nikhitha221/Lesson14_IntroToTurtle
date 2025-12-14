import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(1000,1000)
pen = turtle.Turtle()
sides = int(input("Enter the number of sides"))
length = int(input("Enter the side length"))
angle = 360 / sides
for i in range(sides):
    pen.forward(length)
    pen.right(angle)
turtle.done()