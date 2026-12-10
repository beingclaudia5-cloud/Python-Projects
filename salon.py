import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, "bookings.json")

# Services with prices
SERVICES = {
    "1": ("Wig Install", 450),
    "2": ("Hair Wash + Blow", 150),
    "3": ("Braids", 350),
    "4": ("Manicure", 180),
    "5": ("Pedicure", 200),
    "6": ("Makeup", 300),
}

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        bookings = json.load(f)
else:
    bookings = []

def save():
    with open(FILE, "w") as f:
        json.dump(bookings, f, indent=2)

def show_services():
    print("\n--- SERVICES ---")
    for key, (name, price) in SERVICES.items():
        print(f"{key}. {name} - R{price}")

def show_bookings():
    print("\n--- ALL BOOKINGS ---")
    if not bookings:
        print("No bookings yet.")
    for b in bookings:
        print(f"{b['client']} | {b['service']} | {b['date']} {b['time']} | R{b['price']}")
    print("--------------------")

while True:
    print("\n1. Book Appointment")
    print("2. View Bookings")
    print("3. Exit")
    choice = input("Choose: ")

    if choice == "1":
        show_services()
        s = input("Choose service number: ")
        if s not in SERVICES:
            print("Invalid service, try again")
            continue
        service_name, price = SERVICES[s]
        client = input("Client name: ")
        date = input("Date (e.g. 12 Dec): ")
        time = input("Time (e.g. 10:00): ")
        bookings.append({
            "client": client,
            "service": service_name,
            "price": price,
            "date": date,
            "time": time
        })
        save()
        print(f"✅ Booked! {client} - {service_name} on {date} at {time} - R{price}")
    elif choice == "2":
        show_bookings()
    elif choice == "3":
        print("Bye!")
        break
    else:
        print("Try again")