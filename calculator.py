from operations import (
    add,
    subtract,
    multiply,
    divide,
    power,
    modulus,
    floor_divide,
)


class Calculator:
    def compute(self, choice, a, b):
        operations = {
            "1": add,
            "2": subtract,
            "3": multiply,
            "4": divide,
            "5": power,
            "6": modulus,
            "7": floor_divide,
        }

        operation = operations.get(choice)
        if operation:
            return operation(a, b)

        return "Invalid operation"