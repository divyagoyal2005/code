# Advanced Calculator

# Prompt the user for two numbers
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

# Display operation choices
print("\nChoose an operation:")
print("1. Addition (+)")
print("2. Subtraction (-)")
print("3. Multiplication (*)")
print("4. Division (/)")
print("5. Modulus (%)")
print("6. Exponentiation (**)")
print("7. Floor Division (//)")

# Taking user choice
choice = input("Enter your choice (1/2/3/4/5/6/7): ")

# Perform the selected operation
if choice == '1':
    result = num1 + num2
    print("Result:", result)
elif choice == '2':
    result = num1 - num2
    print("Result:", result)
elif choice == '3':
    result = num1 * num2
    print("Result:", result)
elif choice == '4':
    if num2 != 0:
        result = num1 / num2
        print("Result:", result)
    else:
        print("Error: Cannot divide by zero.")
elif choice == '5':
    if num2 != 0:
        result = num1 % num2
        print("Result:", result)
    else:
        print("Error: Cannot perform modulus by zero.")
elif choice == '6':
    result = num1 ** num2
    print("Result:", result)
elif choice == '7':
    if num2 != 0:
        result = num1 // num2
        print("Result:", result)
    else:
        print("Error: Cannot perform floor division by zero.")
else:
    print("Invalid choice. Please select a valid operation.")
