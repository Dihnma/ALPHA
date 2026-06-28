from readingfile import ShapeCanvas

def main():
    print("=" * 50)
    print("   RANDOM SHAPES — OOP DRAWING PROGRAM")
    print("=" * 50)
    print("\n  Shapes  : Square, Rectangle, Triangle,")
    print("            Hexagon, Octagon")
    print("  Order   : Randomly shuffled each run")
    print("  Colours : Arbitrary per shape")
    print("  BG      : Random each run")

    canvas = ShapeCanvas()
    canvas.summary()

    print("\n  Opening window... (close it to exit)\n")
    canvas.draw_all()


if __name__ == "__main__":
    main()
