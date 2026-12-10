import json
import os
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, "library.json")

class Book:
    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.copies = copies
        self.borrowed = []  # list of {user, due_date}

    def borrow(self, user):
        if self.copies <= 0:
            print(f"❌ '{self.title}' is out of stock!")
            return False
        self.copies -= 1
        due = (datetime.now() + timedelta(days=14)).strftime("%d %b %Y")
        self.borrowed.append({"user": user, "due": due})
        print(f"✅ {user} borrowed '{self.title}'. Due: {due}")
        return True

    def return_book(self, user):
        for b in self.borrowed:
            if b["user"].lower() == user.lower():
                self.borrowed.remove(b)
                self.copies += 1
                print(f"✅ {user} returned '{self.title}'")
                return True
        print(f"❌ {user} didn't borrow this book")
        return False

    def to_dict(self):
        return {"title": self.title, "author": self.author, "copies": self.copies, "borrowed": self.borrowed}

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        data = json.load(f)
    books = {k: Book(v["title"], v["author"], v["copies"]) for k, v in data.items()}
    for k, v in data.items():
        books[k].borrowed = v["borrowed"]
else:
    books = {
        "1": Book("Things Fall Apart", "Chinua Achebe", 3),
        "2": Book("Born A Crime", "Trevor Noah", 2),
        "3": Book("The Alchemist", "Paulo Coelho", 1),
    }

def save():
    with open(FILE, "w") as f:
        json.dump({k: v.to_dict() for k, v in books.items()}, f, indent=2)

while True:
    print("\n=== CLAUDIA LIBRARY ===")
    print("1. View Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Add New Book")
    print("5. Exit")
    choice = input("Choose: ")

    if choice == "1":
        for k, b in books.items():
            print(f"{k}. {b.title} by {b.author} | Available: {b.copies} | Borrowed: {len(b.borrowed)}")
            for br in b.borrowed:
                print(f"   → Borrowed by {br['user']}, Due {br['due']}")
    elif choice == "2":
        for k, b in books.items():
            print(f"{k}. {b.title} ({b.copies} left)")
        num = input("Book number: ")
        if num in books:
            user = input("Your name: ")
            if books[num].borrow(user):
                save()
        else:
            print("Invalid book")
    elif choice == "3":
        num = input("Book number to return: ")
        if num in books:
            user = input("Your name: ")
            if books[num].return_book(user):
                save()
    elif choice == "4":
        title = input("Title: ")
        author = input("Author: ")
        try:
            copies = int(input("Copies: "))
            new_id = str(len(books) + 1)
            books[new_id] = Book(title, author, copies)
            save()
            print(f"✅ Added '{title}'")
        except:
            print("Copies must be a number!")
    elif choice == "5":
        print("Bye!")
        break
    else:
        print("Try again")