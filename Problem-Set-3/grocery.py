"""Count grocery items and print the list alphabetically."""

def main():
    items = {}

    while True:
        try:
            item = input().strip().lower()
        except EOFError:
            break

        if item:
            items[item] = items.get(item, 0) + 1

    for item in sorted(items):
        print(f"{items[item]} {item.upper()}")


if __name__ == "__main__":
    main()
