"""Personal Expense Tracker - a beginner-friendly console application."""

expenses = []

CATEGORIES = [
    "Food",
    "Transport",
    "Entertainment",
    "Shopping",
    "Education",
    "Other",
]


def add_expense():
    """Ask for expense details and save them."""
    try:
        amount = float(input("Amount: $"))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Please enter a valid number.")
        return

    print("Categories:", ", ".join(CATEGORIES))
    category = input("Category: ").strip().title()
    if category not in CATEGORIES:
        category = "Other"

    description = input("Description: ").strip()
    expenses.append({
        "amount": amount,
        "category": category,
        "description": description,
    })
    print("Expense added successfully!")


def view_expenses():
    """Display all saved expenses."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    print("\n--- All Expenses ---")
    for number, expense in enumerate(expenses, start=1):
        print(
            f"{number}. ${expense['amount']:.2f} | "
            f"{expense['category']} | {expense['description']}"
        )


def show_total():
    """Display the total amount spent."""
    total = sum(expense["amount"] for expense in expenses)
    print(f"Total spent: ${total:.2f}")


def show_by_category():
    """Display spending grouped by category."""
    if not expenses:
        print("No expenses recorded yet.")
        return

    totals = {}
    for expense in expenses:
        category = expense["category"]
        totals[category] = totals.get(category, 0) + expense["amount"]

    print("\n--- Spending by Category ---")
    for category, amount in sorted(totals.items()):
        print(f"{category}: ${amount:.2f}")


def delete_expense():
    """Delete an expense by its displayed number."""
    view_expenses()
    if not expenses:
        return

    try:
        number = int(input("Enter the expense number to delete: "))
        if number < 1 or number > len(expenses):
            print("Invalid expense number.")
            return
        removed = expenses.pop(number - 1)
        print(f"Deleted: {removed['description']}")
    except ValueError:
        print("Please enter a whole number.")


def main():
    """Run the menu until the user chooses to exit."""
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add expense")
        print("2. View all expenses")
        print("3. Show total spent")
        print("4. Spending by category")
        print("5. Delete an expense")
        print("6. Exit")

        choice = input("Choose an option (1-6): ").strip()
        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            show_total()
        elif choice == "4":
            show_by_category()
        elif choice == "5":
            delete_expense()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-6.")


if __name__ == "__main__":
    main()
