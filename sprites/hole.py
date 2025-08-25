from tkinter import Canvas

class Hole:

    def __init__(self, c: Canvas, x, y, radius, fill):
        
        self.c = c
        self.x = x
        self.y = y
        self.radius = radius
        self.fill = fill

        self.id = self.c.create_oval(
            x - radius,
            y - radius,
            x + radius,
            y + radius,
            fill=fill,
            outline=''
        )