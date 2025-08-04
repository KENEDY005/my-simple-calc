#input for the numbers
first_number = float(input("Enter the first number: "))
second_number = float(input("Enter the second number: "))
operation = input("Enter the desired operation (+, -, *, /): ")

if operation == '+':
    result = first_number + second_number
    #using f string to produce output without using format method and easier to read
    print(f"The result of {first_number} + {second_number} is: {result}")
elif operation == '-':
    result = first_number - second_number
    print(f"The result of {first_number} - {second_number} is: {result}")
elif operation == '*':
    result = first_number * second_number
    print(f"The result of {first_number} * {second_number} is: {result}")
elif operation == '/':
    if second_number != 0:
        result = first_number / second_number
        print(f"The result of {first_number} / {second_number} is: {result}")
    else:
        print("Division by zero is not allowed.")
