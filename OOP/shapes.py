import turtle
import random 
SHAPE_COLORS = {
    "circle": "steelblue",
    "square": "tomato",
    "octagon": "mediumseagreen"
}

def draw_circle(self, radius, color):
    self.fillcolor(color)
    self.begin_fill()
    self.circle(radius)
    self.end_fill()
def draw_square(self, size, color):
    self.fillcolor(color)
    self.begin_fill()
    for _ in range(4):
        self.forward(size)
        self.left(90)
    self.end_fill()

def draw_octagon(self, size, color):
    self.fillcolor(color)
    self.begin_fill()
    for _ in range(8):
        self.forward(size)
        self.left(45)
    self.end_fill()

colors = [
        "gold", "orchid", "coral", "teal", "crimson",
        "slateblue", "darkorange"
        ]
colors = random.choices(colors)