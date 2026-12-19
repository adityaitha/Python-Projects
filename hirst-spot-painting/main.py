import turtle as t
import random

color_list = [(133, 164, 202), (225, 150, 101), (30, 43, 64), (201, 136, 148), (163, 59, 49), (236, 212, 88), (44, 101, 147), (136, 181, 161), (148, 64, 72), (51, 41, 45), (161, 32, 29), (60, 115, 99), (59, 48, 45), (170, 29, 32), (215, 83, 73), (236, 167, 157), (230, 163, 168), (36, 61, 55), (15, 96, 71), (33, 60, 106), (172, 188, 219), (194, 99, 108), (106, 126, 158), (18, 83, 105), (175, 200, 188), (35, 150, 209)]
t.colormode(255)
timmesh = t.Turtle()
timmesh.hideturtle()
timmesh.speed("fastest")
timmesh.pensize(15)
timmesh.pu()
timmesh.left(90)
timmesh.fd(300)
timmesh.left(90)
timmesh.fd(400)
timmesh.right(180)
for i in range(5):
    for j in range(10):
        timmesh.dot(20,random.choice(color_list))
        timmesh.fd(50)
    timmesh.left(180)
    timmesh.fd(500)
    timmesh.left(90)
    timmesh.fd(50)
    timmesh.left(90)













screen = t.Screen()
screen.exitonclick()