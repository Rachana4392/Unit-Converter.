
def km_to_miles(km):
    return km * 0.621371

def kg_to_pounds(kg):
    return kg * 2.20462

def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32

while True:
    print("\n=== UNIT CONVERTER ===")
    print("1. KM to Miles")
    print("2. KG to Pounds")
    print("3. Celsius to Fahrenheit")
    print("0. Exit")

    choice = input("Choose option: ").strip()

    if choice == "0":
        print("Thank you!")
        break

    if choice not in ["1", "2", "3"]:
        print("Invalid choice! Try again.")
        continue

    try:
        value = float(input("Enter value: "))

        if choice in ["1", "2"] and value < 0:
            print("Value cannot be negative!")
            continue

        if choice == "1":
            print(f"Miles: {km_to_miles(value):.2f}")

        elif choice == "2":
            print(f"Pounds: {kg_to_pounds(value):.2f}")

        elif choice == "3":
            print(f"Fahrenheit: {celsius_to_fahrenheit(value):.2f}")

    except ValueError:
        print("Invalid input! Enter numbers only.")
