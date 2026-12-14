# Python Calculator


operator = input("Enter an operator: + - * /: ")
num1 = float(input("Enter a number: "))
num2 = float(input("Enter a number: "))

if operator == "+":
    result = (num1 + num2)
    print(f"The result is {result}")
elif operator == "-":
    result = (num1 - num2)
    print(f"The result is {result}")
elif operator == "*":
    result = (num1 * num2)
    print(f"The result is {result}")
elif operator == "/":
    result = (round(num1 / num2, 3))
    print(f"The result is {result}")
else:
    print(f"Operator {operator} not supported.")



