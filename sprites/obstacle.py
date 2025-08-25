from tkinter import Canvas

class Obstacle:

    def __init__(self, c: Canvas, x, y, width, height, fill):
        
        self.c = c
        self.x = x
        self.y = y
        self.width = width
        self.height = height
        self.fill = fill

        self.id = self.c.create_rectangle(
            x - width / 2,
            y - height / 2,
            x + width / 2,
            y + height / 2,
            fill=fill,
            outline=''
        )