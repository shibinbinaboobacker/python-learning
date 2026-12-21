# Enter numbers
# choose operation (Multiply, Divide, Add, Subtract)
# Show result

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
m = "Multiply"
d = "Divide"
a = "Add"
s = "Subtract"

print("*" * 20)
print("Operations available:")
print(m)
print(d)
print(a)
print(s)
print("*" * 20)
operation = input("Choose operation :")
if operation == m:
    result = num1 * num2
    print(f"The result of multiplying {num1} and {num2} is: {result}")
elif operation == d:
    if num2 != 0:
        result = num1 / num2
        print(f"The result of dividing {num1} by {num2} is: {result}")
    else:
        print("Error: Division by zero is not allowed.")
elif operation == a:
    result = num1 + num2
    print(f"The result of adding {num1} and {num2} is: {result}")
elif operation == s:
    result = num1 - num2
    print(f"The result of subtracting {num2} from {num1} is: {result}")
else:
    print("Invalid operation selected. Please choose from Multiply, Divide, Add, or Subtract.")
