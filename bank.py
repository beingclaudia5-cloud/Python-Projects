import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, "bank.json")

class BankAccount:
    def __init__(self, name, pin, balance=0):
        self.name = name
        self.pin = pin
        self.balance = balance
        self.history = []

    def deposit(self, amount):
        if amount <= 0:
            print("Amount must be more than 0!")
            return
        self.balance += amount
        self.history.append(f"Deposited R{amount}")
        print(f"✅ Deposited R{amount}. Balance: R{self.balance}")

    def withdraw(self, amount):
        if amount <= 0:
            print("Amount must be more than 0!")
            return
        if amount > self.balance:
            print("❌ Not enough money!")
            return
        self.balance -= amount
        self.history.append(f"Withdrew R{amount}")
        print(f"✅ Withdrew R{amount}. Balance: R{self.balance}")

    def show_history(self):
        print(f"\n--- {self.name}'s History ---")
        if not self.history:
            print("No transactions yet")
        for h in self.history:
            print(h)
        print(f"Balance: R{self.balance}")

    def to_dict(self):
        return {"name": self.name, "pin": self.pin, "balance": self.balance, "history": self.history}

# Load accounts
if os.path.exists(FILE):
    with open(FILE, "r") as f:
        data = json.load(f)
    accounts = {k: BankAccount(v["name"], v["pin"], v["balance"]) for k, v in data.items()}
    for k, v in data.items():
        accounts[k].history = v["history"]
else:
    accounts = {}

def save():
    with open(FILE, "w") as f:
        json.dump({k: v.to_dict() for k, v in accounts.items()}, f, indent=2)

print("=== CLAUDIA BANK ===")
acc_num = input("Enter account number: ")

if acc_num not in accounts:
    print("New account! Let's create it.")
    name = input("Your name: ")
    pin = input("Create 4-digit PIN: ")
    accounts[acc_num] = BankAccount(name, pin, 0)
    save()
    print(f"Welcome {name}!")

account = accounts[acc_num]
pin_try = input("Enter PIN: ")

if pin_try != account.pin:
    print("❌ Wrong PIN! Access denied.")
else:
    print(f"\nWelcome back {account.name}!")
    while True:
        print("\n1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. History")
        print("5. Exit")
        choice = input("Choose: ")

        if choice == "1":
            try:
                amt = float(input("Deposit amount R: "))
                account.deposit(amt)
                save()
            except:
                print("Enter a number!")
        elif choice == "2":
            try:
                amt = float(input("Withdraw amount R: "))
                account.withdraw(amt)
                save()
            except:
                print("Enter a number!")
        elif choice == "3":
            print(f"Balance: R{account.balance}")
        elif choice == "4":
            account.show_history()
        elif choice == "5":
            print("Thanks for banking with us!")
            break
        else:
            print("Try again")