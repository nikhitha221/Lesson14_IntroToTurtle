import turtle
turtle.Screen().bgcolor("blue")
turtle.Screen().setup(1000,1000)
pen = turtle.Turtle()

pen.forward(100)
pen.left(120)
pen.forward(100)
pen.left(120)
pen.forward(100)

pen.penup()
pen.right(150)
pen.forward(50)
pen.pendown()
pen.right(90)

pen.forward(100)
pen.right(120)
pen.forward(100)
pen.right(120)
pen.forward(100)

turtle.done()