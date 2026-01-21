import turtle

screen = turtle.Screen().bgcolor("black")
board = turtle.Turtle()

# Star
star = turtle.Turtle()
star.color("yellow") 
star.speed(0) 

star.begin_fill()

for _ in range(5):
    star.forward(200) 
    star.right(144)   
turtle.done()