import turtle
import math

t = turtle.Turtle()
t.color("blue", "green")
t.speed(100)


for i in range (2000):
    t.forward(math.sqrt(i))
    t.left(i%59)



turtle.done()