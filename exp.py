import csv
import os
from datetime import datetime
from collections import defaultdict

FILE_NAME = "expenses.csv"
FIELDNAMES = ["date", "category", "description", "amount"]


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def read_expenses():
    create_file()
    expenses = []

    with open(FILE_NAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            try:
                datetime.strptime(row["date"], "%Y-%m-%d")

                amount = float(row["amount"])
                if amount <= 0:
                    continue

                category = row["category"].strip()
                description = row["description"].strip()

                if not category or not description:
                    continue

                expenses.append({
                    "date": row["date"],
                    "category": category,
                    "description": description,
                    "amount": amount
                })

            except (ValueError, TypeError, KeyError):
                print("Skipping invalid expense record.")

    return expenses


def save_expense(expense):
    create_file()

    with open(FILE_NAME, "a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(expense)


def add_expense():
    print("\n--- Add Expense ---")

    while True:
        date_text = input("Date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date_text, "%Y-%m-%d")
            break
        except ValueError:
            print("Invalid date. Please enter YYYY-MM-DD.")

    category = input("Category: ").strip()

    while not category:
        print("Category cannot be empty.")
        category = input("Category: ").strip()

    description = input("Description: ").strip()

    while not description:
        print("Description cannot be empty.")
        description = input("Description: ").strip()

    while True:
        try:
            amount = float(input("Amount: ₹"))

            if amount <= 0:
                print("Amount must be greater than zero.")
                continue

            break

        except ValueError:
            print("Please enter a valid amount.")

    expense = {
        "date": date_text,
        "category": category,
        "description": description,
        "amount": amount
    }

    save_expense(expense)

    print("\nExpense added successfully!")


def view_expenses(expenses=None):
    print("\n--- Expense Records ---")

    if expenses is None:
        expenses = read_expenses()

    if not expenses:
        print("No expenses found.")
        return

    print(f"{'Date':<12} {'Category':<15} {'Description':<25} {'Amount':>12}")
    print("-" * 68)

    for item in expenses:
        print(
            f"{item['date']:<12} "
            f"{item['category']:<15} "
            f"{item['description'][:24]:<25} "
            f"{item['amount']:>12.2f}"
        )

    total = sum(item["amount"] for item in expenses)

    print("-" * 68)
    print(f"Total Expenses: ₹{total:.2f}")


def filter_expenses():
    expenses = read_expenses()

    if not expenses:
        print("No expenses available.")
        return

    print("\n1. Filter by Category")
    print("2. Filter by Date")

    choice = input("Enter your choice: ")

    if choice == "1":
        category = input("Enter category: ").strip().lower()

        filtered = [
            e for e in expenses
            if e["category"].lower() == category
        ]

    elif choice == "2":
        date_text = input("Enter date (YYYY-MM-DD): ")

        try:
            datetime.strptime(date_text, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.")
            return

        filtered = [
            e for e in expenses
            if e["date"] == date_text
        ]

    else:
        print("Invalid choice.")
        return

    view_expenses(filtered)


def category_summary():
    expenses = read_expenses()

    if not expenses:
        print("No expenses available.")
        return

    totals = defaultdict(float)

    for expense in expenses:
        totals[expense["category"]] += expense["amount"]

    print("\n--- Category Summary ---")
    print(f"{'Category':<20} {'Total (₹)':>15}")
    print("-" * 37)

    for category, total in sorted(totals.items()):
        print(f"{category:<20} {total:>15.2f}")

    grand_total = sum(totals.values())

    print("-" * 37)
    print(f"{'Grand Total':<20} {grand_total:>15.2f}")


def main():
    create_file()

    while True:
        print("\n========== EXPENSE TRACKER ==========")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. Filter Expenses")
        print("4. Category Summary")
        print("5. Exit")

        choice = input("\nEnter your choice (1-5): ")

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            filter_expenses()

        elif choice == "4":
            category_summary()

        elif choice == "5":
            print("Thank you for using Expense Tracker!")
            break

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()