"""Convert dates to ISO 8601 format (YYYY-MM-DD)."""

MONTHS = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
]


def main():
    while True:
        date = input("Date: ").strip()

        try:
            if "/" in date:
                month, day, year = date.split("/")
                month = int(month)
                day = int(day)
                year = int(year)
            else:
                month_name, remainder = date.split(" ", 1)
                day_text, year_text = remainder.split(",")
                month = MONTHS.index(month_name.title()) + 1
                day = int(day_text.strip())
                year = int(year_text.strip())

            if not 1 <= month <= 12 or not 1 <= day <= 31 or year < 1:
                continue

            print(f"{year:04}-{month:02}-{day:02}")
            break
        except (ValueError, TypeError):
            continue


if __name__ == "__main__":
    main()
