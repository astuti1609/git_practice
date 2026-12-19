def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    return a / b


a = float(input("Enter first number: "))
op = input("Enter an operator (+, -, *, /): ")
b = float(input("Enter second number: "))

if op == "+":
    print("Answer:", add(a, b))
elif op == "-":
    print("Answer:", subtract(a, b))
elif op == "*":
    print("Answer:", multiply(a, b))
elif op == "/":
    if b == 0:
        print("Cannot divide by zero")
    else:
        print("Answer:", divide(a, b))
else:
    print("Invalid operator")
