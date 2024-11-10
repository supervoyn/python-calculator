from calculator import Calculator
from utils import display_menu, get_choice, get_number


def main():
    calc = Calculator()

    while True:
        display_menu()
        choice = get_choice()

        if choice == "0":
            print("Goodbye!")
            break

        elif choice in {"1", "2", "3", "4", "5", "6", "7"}:
            try:
                a = get_number("Enter first number: ")
                b = get_number("Enter second number: ")
                result = calc.compute(choice, a, b)
                print(f"Result: {result}\n")
            except ValueError:
                print("Invalid number entered.\n")
        else:
            print("Invalid choice.\n")


if __name__ == "__main__":
    main()