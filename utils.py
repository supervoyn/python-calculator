def display_menu():
    print("\nSimple Python Calculator")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Power")
    print("6. Modulus")
    print("7. Floor Divide")
    print("0. Exit")


def get_choice():
    return input("Choose an option: ").strip()


def get_number(prompt):
    return float(input(prompt))