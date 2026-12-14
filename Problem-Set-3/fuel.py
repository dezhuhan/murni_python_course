"""Convert a fuel fraction into a percentage or E/F."""

def main():
    while True:
        fraction = input("Fraction: ")
        try:
            numerator, denominator = fraction.split("/")
            x = int(numerator)
            y = int(denominator)

            if x < 0 or y <= 0 or x > y:
                continue

            percentage = round(x / y * 100)
            if percentage <= 1:
                print("E")
            elif percentage >= 99:
                print("F")
            else:
                print(f"{percentage}%")
            break
        except (ValueError, ZeroDivisionError):
            continue


if __name__ == "__main__":
    main()
