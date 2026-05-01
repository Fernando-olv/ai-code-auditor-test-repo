def add(a, b):
    return a + b

#Nossa que diferente
def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

# This is a simple command-line calculator that supports basic arithmetic operations.
def main():
    print("Simple Python Calculator")
    print("Available operations: +, -, *, /")
    # Work in a loop to allow multiple calculations until the user decides to quit
    while True:
        expression = input("Enter expression (or q to quit): ").strip()
        if expression.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break

        try:
            parts = expression.split()
            if len(parts) != 3:
                raise ValueError("Please enter a valid expression like '2 + 3'")

            x = float(parts[0])
            op = parts[1]
            y = float(parts[2])

            if op == "+":
                result = add(x, y)
            elif op == "-":
                result = subtract(x, y)
            elif op == "*":
                result = multiply(x, y)
            elif op == "/":
                result = divide(x, y)
            else:
                raise ValueError(f"Unknown operator: {op}")

            print("Result:", result)
        except Exception as exc:
            print("Error:", exc)


if __name__ == "__main__":
    main()
