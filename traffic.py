def main():
    roads = ["A", "B", "C", "D"]
    signals = {road: "red" for road in roads}

    try:
        current = int(input("Enter current signal (0 for A, 1 for B, 2 for C, 3 for D): "))
    except ValueError:
        print("Please enter an integer from 0 to 3.")
        return

    if not 0 <= current < len(roads):
        print("Invalid signal. Enter a value from 0 to 3.")
        return

    for cycle in range(10):
        for road in roads:
            signals[road] = "red"
        signals[roads[current]] = "green"

        print(f"Cycle {cycle + 1}")
        print(signals)
        current = (current + 1) % len(roads)


if __name__ == "__main__":
    main()
