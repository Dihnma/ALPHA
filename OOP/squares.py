import turtle
import random


COLORS = [
    "steelblue", "tomato", "mediumseagreen", "gold", "orchid",
    "coral", "teal", "crimson", "slateblue", "darkorange",
    "hotpink", "limegreen", "royalblue", "salmon", "turquoise",
    "plum", "sienna", "khaki", "mediumvioletred", "cadetblue"
]


class Square:
    """Represents a single drawable square."""

    def __init__(self, size, x, y, color):
        self.size = size
        self.x = x
        self.y = y
        self.color = color

    def draw(self, t):
        """Draw this square using the given turtle."""
        t.penup()
        t.goto(self.x, self.y)
        t.pendown()
        t.fillcolor(self.color)
        t.begin_fill()
        for _ in range(4):
            t.forward(self.size)
            t.left(90)
        t.end_fill()

    def __repr__(self):
        return (f"Square(size={self.size}, x={self.x:.1f}, "
                f"y={self.y:.1f}, color='{self.color}')")


class SquareDrawer:
    """Manages a turtle screen and draws multiple random squares."""

    def __init__(self, n, min_size=30, max_size=100,
                 canvas_width=700, canvas_height=600):
        """
        Parameters
        ----------
        n            : number of squares to draw
        min_size     : smallest possible side length
        max_size     : largest possible side length
        canvas_width : width of the turtle window
        canvas_height: height of the turtle window
        """
        self.n = n
        self.min_size = min_size
        self.max_size = max_size
        self.canvas_width = canvas_width
        self.canvas_height = canvas_height
        self.squares = []

        self._generate_squares()

    def _random_square(self):
        """Create one Square with random size, position, and colour."""
        size = random.randint(self.min_size, self.max_size)
        # Keep squares within the visible canvas
        margin = size + 10
        half_w = self.canvas_width // 2 - margin
        half_h = self.canvas_height // 2 - margin
        x = random.uniform(-half_w, half_w)
        y = random.uniform(-half_h, half_h)
        color = random.choice(COLORS)
        return Square(size, x, y, color)

    def _generate_squares(self):
        """Generate n Square objects."""
        self.squares = [self._random_square() for _ in range(self.n)]

    def draw_all(self):
        """Set up the screen and draw every square."""
        screen = turtle.Screen()
        screen.title(f"Random Squares — n = {self.n}")
        screen.bgcolor("white")
        screen.setup(width=self.canvas_width, height=self.canvas_height)
        screen.tracer(0)          # Turn off animation for instant drawing

        t = turtle.Turtle()
        t.hideturtle()
        t.speed(0)
        t.pensize(1)
        t.pencolor("black")

        for sq in self.squares:
            sq.draw(t)

        screen.update()           # Render everything at once

        # Label
        t.penup()
        t.goto(0, self.canvas_height // 2 - 25)
        t.pencolor("#333333")
        t.write(
            f"{self.n} Random Squares",
            align="center",
            font=("Arial", 13, "bold")
        )

        screen.mainloop()

    def summary(self):
        """Print a summary of all generated squares."""
        print(f"\n{self.n} squares generated:")
        for i, sq in enumerate(self.squares, 1):
            print(f"  {i:>3}. {sq}")
