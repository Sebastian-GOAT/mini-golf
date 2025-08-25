import tkinter as tk
from PIL import Image, ImageTk

from sprites.ball import Ball
from sprites.obstacle import Obstacle
from sprites.moving_obstacle import MovingObstacle
from sprites.hole import Hole

vw = vh = 700

root = tk.Tk()
root.title('Mini golf')
root.geometry(f'{vw}x{vh}')
root.resizable(False, False)

icon_image = Image.open('assets/minigolf.png')
tk_icon = ImageTk.PhotoImage(icon_image)

root.iconphoto(True, tk_icon)

c = tk.Canvas(root, width=vw, height=vh)
c.pack()

# Logic here

hole = Hole(c, 615, 620, 15, 'blue')

circular_moving_obstacle = MovingObstacle(c, 450, 200, 75, 75, 'black', 3)
straight_moving_obstacle = MovingObstacle(c, 560, 500, 50, 250, 'black', 2)

bounds_thickness = 50

obstacles = [
    # Bounds
    Obstacle(c, vw / 2, bounds_thickness / 2, vw, bounds_thickness, 'black'),       # Top
    Obstacle(c, vw / 2, vw - bounds_thickness / 2, vw, bounds_thickness, 'black'),  # Bottom
    Obstacle(c, bounds_thickness / 2, vh / 2, bounds_thickness, vw, 'black'),       # Left
    Obstacle(c, vw - bounds_thickness / 2, vh / 2, bounds_thickness, vw, 'black'),  # Right
    # Obstacles
    Obstacle(c, 150, 200, 50, 400, 'black'),
    Obstacle(c, 250, 550, 200, 50, 'black'),
    Obstacle(c, 350, 400, 100, 100, 'black'),
    # Moving obstacles
    circular_moving_obstacle,
    straight_moving_obstacle
]

ball = Ball(c, 65, 65, 10, 'red', obstacles, hole)

FPS = 24 # Doesn't include deltaTime

def loop():

    ball.update()

    circular_moving_obstacle.update(110, 45)
    straight_moving_obstacle.update(0, 30)

    # Fix collisions with moving obstacles

    for obstacle in [circular_moving_obstacle, straight_moving_obstacle]:
        if ball.is_colliding(obstacle):
            if ball.x > obstacle.x:
                ball.x = obstacle.x + obstacle.width / 2 + ball.radius
            else:
                ball.x = obstacle.x - obstacle.width / 2 - ball.radius
            ball.update()

    root.after(int(1000 % FPS), loop)

def on_click(event):

    x = event.x
    y = event.y

    ball.vx = (x - ball.x) / 12
    ball.vy = (y - ball.y) / 12

# Loop

c.bind('<Button-1>', on_click)

loop()
root.mainloop()