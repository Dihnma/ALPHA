from shapes import SHAPE_COLORS

def main():
    print("=" * 45)
    print("        SHAPE DRAWING PROGRAM")
    print("=" * 45)
    print("\nAvailable shapes:")
    print("  1. Circle")
    print("  2. Square")
    print("  3. Octagon")
    print()

    while True:
        choice = input("Choose a shape (1/2/3 or name): ").strip().lower()
        if choice in ("1", "circle"):
            shape = "circle"
            break
        elif choice in ("2", "square"):
            shape = "square"
            break
        elif choice in ("3", "octagon"):
            shape = "octagon"
            break
        else:
            print("  Invalid choice. Please enter 1, 2, 3, or the shape name.")

    print(f"\nYou selected: {shape.upper()}")

    if shape == "circle":
        while True:
            try:
                radius = float(input("  Enter the radius (e.g. 100): "))
                if radius <= 0:
                    print("  Radius must be a positive number.")
                    continue
                break
            except ValueError:
                print("  Please enter a valid number.")
    else:
        label = "side length" if shape == "octagon" else "side size"
        while True:
            try:
                size = float(input(f"  Enter the {label} (e.g. 150): "))
                if size <= 0:
                    print("  Size must be a positive number.")
                    continue
                break
            except ValueError:
                print("  Please enter a valid number.")

    color = random.choices(color)
    print(f"\nDrawing a {color} {shape}... (close the window when done)")

