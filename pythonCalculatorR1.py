num1 = float(input("Enter the first number: "))
operator = input("Enter the operation you wish to perform (+, -, *, /): ")
num2 = float(input("Enter the second number: "))

if operator == '+':
    result = num1 + num2
elif operator == '-':
    result = num1 - num2
elif operator == '*':
    result = num1 * num2
elif operator == '/':
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero is not allowed.")
        exit()
else:
    print("Error: Invalid operator entered.")
    exit()

print(f"{num1} {operator} {num2} = {result}")
