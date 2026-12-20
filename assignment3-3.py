
class Calculator:
    def calculate(self, num1, num2, operator):
        if operator == "+":
            return num1 + num2

        elif operator == "-":
            return num1 - num2

        elif operator == "*":
            return num1 * num2

        elif operator == "/":
            try:
                return num1 / num2
            except ZeroDivisionError:
                return "Cannot divide by zero"

        else:
            return "Invalid operator"


# Taking user input
while True:
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        operator = input("Enter operator: ")

        calc = Calculator()
        result = calc.calculate(num1, num2, operator)

        print("Result:", result)

    except ValueError:
        print("Please enter valid numbers")

    choice = input("Continue? (yes/no): ")

    if choice.strip().lower() == "no":
        break

        
    
    
        
