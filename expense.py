import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, "expenses.json")

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        expenses = json.load(f)
else:
    expenses = []

def save():
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)

def show_total():
    total = sum(e["amount"] for e in expenses)
    print(f"\n💰 TOTAL SPENT: R{total}")
    return total

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Spent")
    print("4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        item = input("What did you buy? ")
        amount = float(input("How much? R"))
        category = input("Category (food/transport/beauty/other): ")
        expenses.append({"item": item, "amount": amount, "category": category})
        save()
        print(f"✅ Added: {item} - R{amount}")
    elif choice == "2":
        print("\n--- EXPENSES ---")
        if not expenses:
            print("No expenses yet")
        for e in expenses:
            print(f"{e['item']} | R{e['amount']} | {e['category']}")
    elif choice == "3":
        show_total()
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Try again")