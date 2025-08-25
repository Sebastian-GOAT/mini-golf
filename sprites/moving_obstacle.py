from sprites.obstacle import Obstacle
from math import sin, cos, radians

class MovingObstacle(Obstacle):

    def __init__(self, c, x, y, width, height, fill, speed):

        super().__init__(c, x, y, width, height, fill)

        self.theta = 0
        self.speed = speed
        self.init_x = x
        self.init_y = y

    def update_coords(self):

        self.c.coords(
            self.id,
            self.x - self.width / 2,
            self.y - self.height / 2,
            self.x + self.width / 2,
            self.y + self.height / 2
        )

    def update(self, joy_x, joy_y):

        self.x = self.init_x + joy_x * sin(radians(self.theta))
        self.y = self.init_y + joy_y * cos(radians(self.theta))

        self.update_coords()

        self.theta = (self.theta + self.speed) % 360