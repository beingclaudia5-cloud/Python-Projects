while True:
    print("\n--- GRADE CALCULATOR ---")
    name = input("Student name (or 'exit' to stop): ")
    if name.lower() == "exit":
        break

    try:
        maths = float(input("Maths mark /100: "))
        english = float(input("English mark /100: "))
        science = float(input("Science mark /100: "))
    except:
        print("Please enter numbers only!")
        continue

    average = (maths + english + science) / 3

    if average >= 80:
        grade = "A - Excellent!"
    elif average >= 70:
        grade = "B - Very Good!"
    elif average >= 60:
        grade = "C - Good"
    elif average >= 50:
        grade = "D - Pass"
    else:
        grade = "F - Fail, keep trying!"

    print(f"\n📊 {name}'s Results:")
    print(f"Average: {average:.1f}%")
    print(f"Grade: {grade}")