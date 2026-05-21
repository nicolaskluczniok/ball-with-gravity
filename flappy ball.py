import pgzrun
import random

WIDTH = 600
HEIGHT = 600

TITLE = "flappy ball"

class Ball():
    def __init__(self, x, y, radius):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = "purple"
        self.vx = 20
        self.vy = 0
    def drawcircle(self):
        screen.draw.filled_circle((self.x, self.y), self.radius, self.color)
ball1 = Ball(150,150,30)

gravity = 1500

def draw():
    screen.fill("black")
    ball1.drawcircle()
def update(dt):
    uy = ball1.vy
    ball1.vy = uy + gravity * dt
    ball1.y += (uy + ball1.vy) * 0.5 * dt

    if ball1.y >= 570:
        ball1.vy = ball1.vy * -1 
    ball1.x += ball1.vx * dt
    
    if ball1.x >= 570:
        ball1.vx = ball1.vx * -1

    if ball1.x <= 30:
        ball1.vx = ball1.vx * -1
    
    
pgzrun.go()
    