import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, "todos.json")

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        todos = json.load(f)
else:
    todos = []

def save():
    with open(FILE, "w") as f:
        json.dump(todos, f, indent=2)

while True:
    print("\n1. Add Task")
    print("2. View Tasks")
    print("3. Mark Done")
    print("4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        task = input("New task: ")
        todos.append({"task": task, "done": False})
        save()
        print(f"✅ Added: {task}")
    elif choice == "2":
        print("\n--- MY TASKS ---")
        if not todos:
            print("No tasks yet")
        for i, t in enumerate(todos, 1):
            status = "✅" if t["done"] else "⬜"
            print(f"{i}. {status} {t['task']}")
    elif choice == "3":
        for i, t in enumerate(todos, 1):
            status = "✅" if t["done"] else "⬜"
            print(f"{i}. {status} {t['task']}")
        try:
            num = int(input("Which number is done? "))
            todos[num-1]["done"] = True
            save()
            print("✅ Marked done!")
        except:
            print("Invalid number")
    elif choice == "4":
        print("Bye!")
        break
    else:
        print("Try again")