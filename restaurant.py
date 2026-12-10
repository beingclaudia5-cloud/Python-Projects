MENU = {
    "1": {"name": "Kota", "price": 35},
    "2": {"name": "Pap & Wors", "price": 80},
    "3": {"name": "Burger & Chips", "price": 95},
    "4": {"name": "Bunny Chow", "price": 65},
    "5": {"name": "Amagwinya (2)", "price": 25},
    "6": {"name": "Coke", "price": 22},
    "7": {"name": "Stoney", "price": 22},
}

cart = []
name = input("Customer name: ")
print(f"\nWelcome {name} to CLAUDIA'S KITCHEN!")

while True:
    print("\n--- MENU ---")
    for k, v in MENU.items():
        print(f"{k}. {v['name']} - R{v['price']}")
    print("C. Checkout")
    print("X. Cancel")

    choice = input("Choose item (or C/X): ").upper()

    if choice == "C":
        break
    elif choice == "X":
        print("Order cancelled!")
        cart = []
        break
    elif choice in MENU:
        try:
            qty = int(input(f"How many {MENU[choice]['name']}? "))
            if qty <= 0:
                print("Must be 1 or more!")
                continue
            cart.append({"name": MENU[choice]["name"], "price": MENU[choice]["price"], "qty": qty})
            print(f"✅ Added {qty}x {MENU[choice]['name']}")
        except:
            print("Enter a number!")
    else:
        print("Invalid choice!")

if cart:
    print("\n" + "="*35)
    print(f"RECEIPT - CLAUDIA'S KITCHEN")
    print(f"Customer: {name}")
    print("="*35)

    subtotal = 0
    for item in cart:
        total = item["price"] * item["qty"]
        subtotal += total
        print(f"{item['qty']}x {item['name']} @ R{item['price']} = R{total}")

    print("-"*35)
    print(f"Subtotal: R{subtotal}")

    # Discount logic - HARD part!
    discount = 0
    if subtotal >= 200:
        discount = subtotal * 0.10
        print(f"Discount (10% over R200): -R{discount:.2f}")
    elif subtotal >= 100:
        discount = subtotal * 0.05
        print(f"Discount (5% over R100): -R{discount:.2f}")

    after_discount = subtotal - discount
    vat = after_discount * 0.15
    print(f"VAT (15%): R{vat:.2f}")
    final = after_discount + vat
    print(f"TOTAL TO PAY: R{final:.2f}")
    print("="*35)

    try:
        paid = float(input(f"Amount paid R: "))
        if paid < final:
            print(f"❌ Not enough! Still need R{final - paid:.2f}")
        else:
            print(f"Change: R{paid - final:.2f}")
            print(f"Thank you {name}! Enjoy! 🍔")
    except:
        print("Enter a number!")