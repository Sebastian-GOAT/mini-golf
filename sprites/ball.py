from tkinter import Canvas
from sprites.obstacle import Obstacle

class Ball:

    def __init__(self, c: Canvas, x, y, radius, fill, obstacles, hole):
        
        self.c = c
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.drag_energy_loss = 0.96  #  Energy loss by drag 0-1
        self.bounce_energy_loss = 0.79 # Energy loss on bounce 0-1
        self.radius = radius
        self.fill = fill
        self.obstacles = obstacles
        self.hole = hole

        self.id = self.c.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            fill=fill,
            outline='black',
            width=3
        )

    def update_coords(self):

        self.c.coords(
            self.id,
            self.x - self.radius,
            self.y - self.radius,
            self.x + self.radius,
            self.y + self.radius
        )

    def is_colliding(self, obj: Obstacle):
            
        half_w = obj.width / 2
        half_h = obj.height / 2

        closest_x = max(obj.x - half_w, min(self.x, obj.x + half_w))
        closest_y = max(obj.y - half_h, min(self.y, obj.y + half_h))

        dx = self.x - closest_x
        dy = self.y - closest_y

        return dx * dx + dy * dy <= self.radius * self.radius
    
    def is_in_hole(self):

        dx_hole = self.x - self.hole.x
        dy_hole = self.y - self.hole.y

        distance_sq = dx_hole * dx_hole + dy_hole * dy_hole
        radius_sum = self.radius + self.hole.radius

        return distance_sq <= radius_sum * radius_sum
    
    def move(self, dx, dy):

        self.x += dx

        # Hole check
        if self.is_in_hole():

            self.vx = 0
            self.vy = 0
            self.c.delete(self.id)

        # Collision check
        for obstacle in self.obstacles:
            if self.is_colliding(obstacle):

                normal = dx // abs(dx) if dx != 0 else 0
                while self.is_colliding(obstacle):
                    self.x -= normal
                self.vx *= -self.bounce_energy_loss
                break

        self.y += dy

        # Hole check


        # Collision check
        for obstacle in self.obstacles:
            if self.is_colliding(obstacle):

                normal = dy // abs(dy) if dy != 0 else 0
                while self.is_colliding(obstacle):
                    self.y -= normal
                self.vy *= -self.bounce_energy_loss
                break

        self.update_coords()

    def update(self):

        self.vx *= self.drag_energy_loss
        self.vy *= self.drag_energy_loss

        self.move(self.vx, self.vy)