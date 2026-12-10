password = input("Enter your secret password: ").strip()
first = password[0]
last = password[-1]
print(f"Your password hint: It starts with {first.upper()} and ends with {last.upper()}")