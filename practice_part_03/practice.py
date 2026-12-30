# User input the number:
a = int(input("Enter number of a: "))
b = int(input("Enter number of b: "))

# User input the operation:
arithmetic_operation = input("Enter operation (+, -, *, /, %, **): ")

# Perform with conditional statement:
if arithmetic_operation == "+":
    print("result: ", a + b)
elif arithmetic_operation == "-":
    print("result: ", a - b)
elif arithmetic_operation == "*":
    print("result: ", a * b)
elif arithmetic_operation == "/":
    print("result: ", a / b)
elif arithmetic_operation == "%":
    print("result: ", a % b)
elif arithmetic_operation == "**":
    print("result: ", a ** b)
else:
    print("Please enter valid number and arithmetic sign.")