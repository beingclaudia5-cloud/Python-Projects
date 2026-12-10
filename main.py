import json
import os

FILE = "stock.json"

# Load stock if file exists, else start empty
if os.path.exists(FILE):
    with open(FILE, "r") as f:
        stock = json.load(f)
else:
    stock = {}

def save():
    with open(FILE, "w") as f:
        json.dump(stock, f, indent=2)

def show_stock():
    print("\n--- CURRENT STOCK ---")
    if not stock:
        print("No products yet.")
    for name, info in stock.items():
        print(f"{name} | Price: R{info['price']} | Qty: {info['qty']}")
        if info['qty'] < 5:
            print("  ⚠️ LOW STOCK!")
    print("---------------------")

while True:
    print("\n1. Add Product")
    print("2. View Stock")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Product name: ")
        price = float(input("Price: R"))
        qty = int(input("Quantity: "))
        stock[name] = {"price": price, "qty": qty}
        save()
        print(f"✅ {name} saved!")
    elif choice == "2":
        show_stock()
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Try again")