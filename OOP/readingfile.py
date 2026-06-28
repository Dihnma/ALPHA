import turtle
import random

COLORS = ["steelblue","tomato","mediumseagreen","gold","orchid","coral",
          "teal","crimson","slateblue","darkorange","hotpink","limegreen",
          "royalblue","salmon","turquoise","plum","sienna","chocolate"]

BG_COLORS = ["ivory","lavender","honeydew","aliceblue","mistyrose",
             "lightyellow","mintcream","seashell","snow","linen","beige"]


class Shape:
    def __init__(self, x, y, color=None):
        self.x, self.y = x, y
        self.color = color or random.choice(COLORS)

    def _prep(self, t):
        t.penup(); t.goto(self.x, self.y); t.pendown()
        t.fillcolor(self.color); t.begin_fill()

    def _polygon(self, t, sides, length, angle):
        self._prep(t)
        for _ in range(sides):
            t.forward(length); t.left(angle)
        t.end_fill()

    def draw(self, t): raise NotImplementedError
    def __repr__(self): return f"{type(self).__name__}(x={self.x:.0f}, y={self.y:.0f}, color='{self.color}')"


class Square(Shape):
    def __init__(self, x, y, size=80, color=None):
        super().__init__(x, y, color); self.size = size
    def draw(self, t): self._polygon(t, 4, self.size, 90)

class Rectangle(Shape):
    def __init__(self, x, y, w=120, h=65, color=None):
        super().__init__(x, y, color); self.w, self.h = w, h
    def draw(self, t):
        self._prep(t)
        for s in [self.w, self.h, self.w, self.h]:
            t.forward(s); t.left(90)
        t.end_fill()

class Triangle(Shape):
    def __init__(self, x, y, size=100, color=None):
        super().__init__(x, y, color); self.size = size
    def draw(self, t): self._polygon(t, 3, self.size, 120)

class Hexagon(Shape):
    def __init__(self, x, y, size=60, color=None):
        super().__init__(x, y, color); self.size = size
    def draw(self, t): self._polygon(t, 6, self.size, 60)

class Octagon(Shape):
    def __init__(self, x, y, size=55, color=None):
        super().__init__(x, y, color); self.size = size
    def draw(self, t): self._polygon(t, 8, self.size, 45)


class ShapeCanvas:
    SHAPES = [Square, Rectangle, Triangle, Hexagon, Octagon]

    def __init__(self, width=800, height=620):
        self.width, self.height = width, height
        self.bg = random.choice(BG_COLORS)
        hw, hh = width // 2 - 130, height // 2 - 130
        self.shapes = [S(random.uniform(-hw, hw), random.uniform(-hh, hh))
                       for S in self.SHAPES]
        random.shuffle(self.shapes)

    def summary(self):
        print(f"\n  Background: {self.bg}")
        for i, s in enumerate(self.shapes, 1):
            print(f"  {i}. {s}")

    def draw_all(self):
        screen = turtle.Screen()
        screen.title("Random Shapes"); screen.bgcolor(self.bg)
        screen.setup(self.width, self.height); screen.tracer(0)
        t = turtle.Turtle()
        t.hideturtle(); t.speed(0); t.pensize(1.5); t.pencolor("#333")
        for s in self.shapes: s.draw(t)
        t.penup(); t.goto(0, self.height // 2 - 28); t.pencolor("#222")
        t.write("Square · Rectangle · Triangle · Hexagon · Octagon",
                align="center", font=("Arial", 11, "bold"))
        screen.update(); screen.mainloop()
