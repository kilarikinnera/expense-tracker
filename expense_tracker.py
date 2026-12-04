
import json
import argparse
import os
import csv
from datetime import date

FILE_NAME = "expenses.json"
BUDGET_FILE = "budgets.json"
CSV_FILE = "expenses.csv"

CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Health",
    "Education",
    "Other"
]


# LOAD EXPENSES
def load_expenses():
    if not os.path.exists(FILE_NAME):
        return []

    with open(FILE_NAME, "r") as file:
        return json.load(file)


# SAVE EXPENSES
def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)


# LOAD BUDGETS
def load_budgets():
    if not os.path.exists(BUDGET_FILE):
        return {}

    with open(BUDGET_FILE, "r") as file:
        return json.load(file)


# SAVE BUDGETS
def save_budgets(budgets):
    with open(BUDGET_FILE, "w") as file:
        json.dump(budgets, file, indent=4)


# ADD EXPENSE
def add_expense(description, amount, category):
    expenses = load_expenses()

    new_id = max(
        [e["id"] for e in expenses],
        default=0
    ) + 1

    expense = {
        "id": new_id,
        "date": str(date.today()),
        "description": description,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    save_expenses(expenses)

    print(f"Expense added successfully (ID: {new_id})")
    check_budget()


# LIST EXPENSES
def list_expenses(category=None, keyword=None):
    expenses = load_expenses()

    if category:
        expenses = [
            e for e in expenses
            if e.get("category", "Other").lower() == category.lower()
        ]

    if keyword:
        expenses = [
            e for e in expenses
            if keyword.lower() in e["description"].lower()
        ]

    if not expenses:
        print("No expenses found.")
        return

    print("\nID   Date         Description       Category          Amount")
    print("-" * 75)

    for e in expenses:
        print(
            f"{e['id']:<4} "
            f"{e['date']:<12} "
            f"{e['description']:<18} "
            f"{e.get('category', 'Other'):<18} "
            f"${e['amount']:.2f}"
        )


# UPDATE EXPENSE
def update_expense(expense_id, description, amount, category):
    expenses = load_expenses()

    for e in expenses:
        if e["id"] == expense_id:

            if description is not None:
                e["description"] = description

            if amount is not None:
                e["amount"] = amount

            if category is not None:
                e["category"] = category

            save_expenses(expenses)
            print("Expense updated successfully")
            check_budget()
            return

    print("Expense not found.")


# DELETE EXPENSE
def delete_expense(expense_id):
    expenses = load_expenses()

    updated = [
        e for e in expenses
        if e["id"] != expense_id
    ]

    if len(updated) == len(expenses):
        print("Expense not found.")
        return

    save_expenses(updated)
    print("Expense deleted successfully")
    check_budget()


# TOTAL AND MONTHLY SUMMARY
def summary(month=None):
    expenses = load_expenses()

    if month is not None:
        current_year = date.today().year

        expenses = [
            e for e in expenses
            if int(e["date"][5:7]) == month
            and int(e["date"][:4]) == current_year
        ]

        month_name = date(current_year, month, 1).strftime("%B")

        print(
            f"Total expenses for {month_name}: "
            f"${sum(e['amount'] for e in expenses):.2f}"
        )

    else:
        total = sum(e["amount"] for e in expenses)
        print(f"Total expenses: ${total:.2f}")


# SET MONTHLY BUDGET
def set_budget(amount):
    if amount <= 0:
        print("Budget must be greater than zero.")
        return

    budgets = load_budgets()
    month = date.today().strftime("%Y-%m")

    budgets[month] = amount
    save_budgets(budgets)

    print(f"Monthly budget set to ${amount:.2f}")
    check_budget()


# CHECK MONTHLY BUDGET
def check_budget():
    budgets = load_budgets()
    month = date.today().strftime("%Y-%m")

    if month not in budgets:
        return

    expenses = load_expenses()

    total = sum(
        e["amount"] for e in expenses
        if e["date"][:7] == month
    )

    budget = budgets[month]
    remaining = budget - total

    print(f"Monthly budget: ${budget:.2f}")
    print(f"Total spent: ${total:.2f}")

    if remaining < 0:
        print(
            f"WARNING! Budget exceeded by "
            f"${abs(remaining):.2f}"
        )
    else:
        print(f"Remaining budget: ${remaining:.2f}")


# CATEGORY-WISE SUMMARY
def category_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses found.")
        return

    totals = {}

    for e in expenses:
        category = e.get("category", "Other")
        totals[category] = totals.get(category, 0) + e["amount"]

    print("\nCategory-wise Expense Summary")
    print("-" * 35)

    for category, amount in sorted(totals.items()):
        print(f"{category:<20} ${amount:.2f}")


# SEARCH EXPENSES
def search_expenses(keyword):
    expenses = load_expenses()

    results = [
        e for e in expenses
        if keyword.lower() in e["description"].lower()
    ]

    if not results:
        print("No matching expenses found.")
        return

    print("\nSearch Results:")

    for e in results:
        print(
            f"ID: {e['id']} | "
            f"{e['description']} | "
            f"{e.get('category', 'Other')} | "
            f"${e['amount']:.2f}"
        )


# EXPORT TO CSV
def export_csv():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available to export.")
        return

    with open(CSV_FILE, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=[
                "id",
                "date",
                "description",
                "amount",
                "category"
            ]
        )

        writer.writeheader()

        for e in expenses:
            writer.writerow({
                "id": e["id"],
                "date": e["date"],
                "description": e["description"],
                "amount": e["amount"],
                "category": e.get("category", "Other")
            })

    print(f"Expenses exported successfully to {CSV_FILE}")


# MAIN FUNCTION
def main():
    parser = argparse.ArgumentParser(
        description="Expense Tracker CLI"
    )

    subparsers = parser.add_subparsers(dest="command")

    # ADD
    add_parser = subparsers.add_parser("add")
    add_parser.add_argument("--description", required=True)
    add_parser.add_argument("--amount", type=float, required=True)
    add_parser.add_argument(
        "--category",
        choices=CATEGORIES,
        default="Other"
    )

    # LIST
    list_parser = subparsers.add_parser("list")
    list_parser.add_argument("--category")
    list_parser.add_argument("--search")

    # UPDATE
    update_parser = subparsers.add_parser("update")
    update_parser.add_argument("--id", type=int, required=True)
    update_parser.add_argument("--description")
    update_parser.add_argument("--amount", type=float)
    update_parser.add_argument("--category", choices=CATEGORIES)

    # DELETE
    delete_parser = subparsers.add_parser("delete")
    delete_parser.add_argument("--id", type=int, required=True)

    # SUMMARY
    summary_parser = subparsers.add_parser("summary")
    summary_parser.add_argument("--month", type=int)

    # BUDGET
    budget_parser = subparsers.add_parser("budget")
    budget_parser.add_argument("--amount", type=float, required=True)

    # CHECK BUDGET
    subparsers.add_parser("check-budget")

    # CATEGORY SUMMARY
    subparsers.add_parser("category-summary")

    # SEARCH
    search_parser = subparsers.add_parser("search")
    search_parser.add_argument("--keyword", required=True)

    # CSV EXPORT
    subparsers.add_parser("export")

    args = parser.parse_args()

    if args.command == "add":
        if args.amount <= 0:
            print("Amount must be greater than zero.")
        else:
            add_expense(
                args.description,
                args.amount,
                args.category
            )

    elif args.command == "list":
        list_expenses(args.category, args.search)

    elif args.command == "update":
        if args.amount is not None and args.amount <= 0:
            print("Amount must be greater than zero.")
        elif (
            args.description is None
            and args.amount is None
            and args.category is None
        ):
            print("Provide something to update.")
        else:
            update_expense(
                args.id,
                args.description,
                args.amount,
                args.category
            )

    elif args.command == "delete":
        delete_expense(args.id)

    elif args.command == "summary":
        if args.month is not None and not 1 <= args.month <= 12:
            print("Month must be between 1 and 12.")
        else:
            summary(args.month)

    elif args.command == "budget":
        set_budget(args.amount)

    elif args.command == "check-budget":
        check_budget()

    elif args.command == "category-summary":
        category_summary()

    elif args.command == "search":
        search_expenses(args.keyword)

    elif args.command == "export":
        export_csv()

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
