# Project: Expense Tracker - Installment 6
# Author: Kristine L. Torre
# Description: Add, lists, and totals during one session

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
    print("Made by: Kristine L. Torre | Installment 6")
    print("=" * 40)

def calculate_tax(subtotal, tax_percent):
    """Return the tax on the subtotal at the given percentage."""
    return subtotal * (tax_percent / 100)

def get_float(prompt):
    """Ask for a number and retry if the input is not numeric."""
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("  Please enter a number.")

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

def add_expense(expenses):
    """Ask for one expense and append its record to the list."""
    item = input("Item? ")
    amount = get_float("Amount? ")
    category = input("Category? ")
    expenses.append({"item": item, "amount": amount, "category": category})
    print(f"  {size_message(amount)}")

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
        print(f"  {number}. {item} ({category}):\t${amount:.1f}")
        number += 1

def show_total(expenses, tax_percent, budget):
    """Calculate the totals and show how the spending compares with the budget."""
    count = len(expenses)
    subtotal = 0.0
    for expense in expenses:
        subtotal += expense["amount"]

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print(f"  Expenses:\t{count}")
    print(f"  Subtotal:\t${subtotal:.1f}")
    print(f"  Tax ({tax_percent:.1f}%):\t${tax:.1f}")
    print(f"  Grand total:\t${total:.1f}")

    if total > budget:
        print(f"  Over budget by ${-left:.1f}!")
    elif total > budget * 0.90:
        print(f"  Careful: only ${left:.1f} left.")
    else:
        print(f"  Within budget. ${left:.1f} left.")

def main():
    """Set up the session and repeat the menu until the user chooses to exit."""
    print_banner()
    expenses = []
    name = input("\nWhat's your name?  ")
    tax_percent = get_float("Tax rate %? ")
    budget = get_float("Your budget? ")
    print(f"Welcome, {name}!")

    choice = ""
    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")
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

