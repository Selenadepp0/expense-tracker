# Project: Expense Tracker - Installment 7
# Author: Kristine L. Torre
# Description: Add, list, total, save, and reload expenses.


def print_banner():
    """Display the expense tracker banner."""
    print("=" * 40)
    print("\t  EXPENSE TRACKER")
    print("\tTrack your expenses!")
    print("=" * 40)


def print_menu():
    """Display the expense tracker menu."""
    print("\nMAIN MENU")
    print("[1] Add an expense")
    print("[2] View all expenses")
    print("[3] Show total spent")
    print("[4] Exit")


def print_footer(name):
    """Say goodbye and display the author and installment."""
    print(f"Goodbye, {name}!")
    print("-" * 40)
    print("Made by: Kristine L. Torre | Installment 7")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal at the given percentage."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the size message for one expense."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def ask_number(prompt):
    """Ask until the user types a number and return it as a float."""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("  Please enter a number, e.g. 4.50")


def load_expenses():
    """Load the saved expenses and return the list."""
    expenses = []
    try:
        with open("expenses.csv", "r") as file:
            for line in file:
                fields = line.strip().split(",")
                if len(fields) < 3:
                    continue
                try:
                    amount = float(fields[1])
                except ValueError:
                    continue
                expenses.append({
                    "item": fields[0],
                    "amount": amount,
                    "category": ",".join(fields[2:])
                })
        print(f"Loaded {len(expenses)} saved expenses.")
    except FileNotFoundError:
        print("No saved expenses yet.")
    return expenses


def save_expenses(expenses):
    """Rewrite the file with one expense per line."""
    with open("expenses.csv", "w") as file:
        for expense in expenses:
            item = expense["item"]
            amount = expense["amount"]
            category = expense["category"]
            file.write(f"{item},{amount},{category}\n")


def add_expense(expenses):
    """Ask for one expense and append its record to the list."""
    item = input("Item? ").strip().replace(",", "")
    amount = ask_number("Amount? ")
    category = input("Category? ").strip().lower()
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")
    save_expenses(expenses)


def show_expenses(expenses):
    """Display each expense with its number, category, and amount."""
    if not expenses:
        print("  No expenses yet.")
        return

    number = 1
    for expense in expenses:
        item = expense["item"]
        category = expense["category"]
        amount = expense["amount"]
        print(f"  {number}. {item} ({category}):\t${amount:.2f}")
        number += 1


def show_total(expenses, tax_percent, budget):
    """Show the expense count, totals, and budget verdict."""
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.2f}")
    print(f"  Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"  Grand total:\t${total:.2f}")

    if total > budget:
        print(f"  Over budget by ${-left:.2f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left:.2f} left.")
    else:
        print(f"  Within budget. ${left:.2f} left.")


def main():
    """Set up the session and repeat the menu until the user exits."""
    print_banner()
    expenses = load_expenses()
    name = input("What's your name? ").strip().title()
    tax_percent = ask_number("Tax rate %? ")
    budget = ask_number("Your budget? ")
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ").strip()
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print_footer(name)
        else:
            print("  Please choose 1, 2, 3 or 4.")


main()