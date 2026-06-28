from squares import SquareDrawer


def main():
    print("=" * 40)
    print("   RANDOM SQUARE DRAWING PROGRAM")
    print("=" * 40)

    while True:
        try:
            n = int(input("\nHow many squares would you like to draw? "))
            if n <= 0:
                print("  Please enter a number greater than 0.")
                continue
            break
        except ValueError:
            print("  Invalid input. Please enter a whole number.")

    print(f"\nGenerating {n} random square(s)...")

    drawer = SquareDrawer(
        n=n,
        min_size=30,
        max_size=100,
    )

    drawer.summary()

    print("\nOpening drawing window... (close it to exit)")
    drawer.draw_all()


if __name__ == "__main__":
    main()
