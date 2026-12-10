import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(BASE, "school.json")

class Student:
    def __init__(self, name, age, grade_level):
        self.name = name
        self.age = age
        self.grade_level = grade_level
        self.marks = {}  # subject: mark

    def add_mark(self, subject, mark):
        self.marks[subject] = mark
        print(f"✅ Added {subject}: {mark}% for {self.name}")

    def average(self):
        if not self.marks:
            return 0
        return sum(self.marks.values()) / len(self.marks)

    def get_grade(self):
        avg = self.average()
        if avg >= 80: return "A"
        if avg >= 70: return "B"
        if avg >= 60: return "C"
        if avg >= 50: return "D"
        return "F"

    def to_dict(self):
        return {"name": self.name, "age": self.age, "grade_level": self.grade_level, "marks": self.marks}

if os.path.exists(FILE):
    with open(FILE, "r") as f:
        data = json.load(f)
    students = {k: Student(v["name"], v["age"], v["grade_level"]) for k, v in data.items()}
    for k, v in data.items():
        students[k].marks = v["marks"]
else:
    students = {}

def save():
    with open(FILE, "w") as f:
        json.dump({k: v.to_dict() for k, v in students.items()}, f, indent=2)

# Teacher Login
print("=== CLAUDIA'S SCHOOL ===")
pin = input("Teacher PIN (hint: first time, make one): ")
if os.path.exists("teacher.txt"):
    with open("teacher.txt") as f:
        saved_pin = f.read().strip()
    if pin != saved_pin:
        print("❌ Wrong PIN!")
        exit()
else:
    with open("teacher.txt", "w") as f:
        f.write(pin)
    print("✅ Teacher PIN set!")

print("Welcome Teacher!")

while True:
    print("\n1. Add Student")
    print("2. Add Mark")
    print("3. View All Students")
    print("4. Search Student")
    print("5. Top Student")
    print("6. Delete Student")
    print("7. Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        try:
            age = int(input("Age: "))
            grade_level = input("Grade (e.g. 10): ")
            sid = str(len(students) + 1)
            students[sid] = Student(name, age, grade_level)
            save()
            print(f"✅ Added {name} (ID {sid})")
        except:
            print("Age must be a number!")

    elif choice == "2":
        for k, s in students.items():
            print(f"{k}. {s.name}")
        sid = input("Student ID: ")
        if sid in students:
            subj = input("Subject: ")
            try:
                mark = float(input("Mark /100: "))
                students[sid].add_mark(subj, mark)
                save()
            except:
                print("Mark must be a number!")
        else:
            print("Invalid ID")

    elif choice == "3":
        print("\n--- ALL STUDENTS ---")
        if not students:
            print("No students yet")
        for k, s in students.items():
            print(f"ID {k} | {s.name} | Age {s.age} | Grade {s.grade_level} | Avg: {s.average():.1f}% | Grade: {s.get_grade()} | Marks: {s.marks}")

    elif choice == "4":
        search = input("Search name: ").lower()
        found = [s for s in students.values() if search in s.name.lower()]
        if found:
            for s in found:
                print(f"Found: {s.name} | Avg: {s.average():.1f}% | Grade: {s.get_grade()} | Marks: {s.marks}")
        else:
            print("Not found")

    elif choice == "5":
        if not students:
            print("No students yet")
        else:
            top = max(students.values(), key=lambda s: s.average())
            print(f"🏆 TOP STUDENT: {top.name} - {top.average():.1f}% (Grade {top.get_grade()})")

    elif choice == "6":
        for k, s in students.items():
            print(f"{k}. {s.name}")
        sid = input("ID to delete: ")
        if sid in students:
            removed = students.pop(sid)
            save()
            print(f"✅ Deleted {removed.name}")
        else:
            print("Invalid ID")

    elif choice == "7":
        print("School closed! Bye Teacher!")
        break
    else:
        print("Try again")