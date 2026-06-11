import os
from art import logo
def clear():
    os.system('cls' if os.name == 'nt' else 'clear')
def add(n1, n2):
    return n1 + n2

def subtract(n1, n2):
    return n1 - n2

def multiply(n1, n2):
    return n1 * n2

def divide(n1, n2):
    return n1 / n2

operation = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

def calculator():
    print(logo)
    num1 = float(input("What's the first number? "))
    calculation_finish = False

    while not calculation_finish:

        for symbol in operation:
            print(symbol)

        operation_symbol = input("Pick an operation: ")
        num2 = float(input("What's the next number? "))

        calculation_function = operation[operation_symbol]
        answer = calculation_function(num1, num2)

        print(f"{num1} {operation_symbol} {num2} = {answer}")

        should_continue = input(
            f"Type 'yes' to continue calculating with {answer}, or type 'no' to start a new calculation: "
        ).lower()

        if should_continue == "yes":
            num1 = answer
        else:
            calculation_finish = True
            clear()
            calculator()

calculator()         