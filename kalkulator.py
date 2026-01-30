import inquirer

while True:
    num1 = float(input("First number: "))
    num2 = float(input("Second number: "))

    operation = input("Choose operation (+, -, *, /): ")

    if operation == "+":
        result = num1 + num2
    elif operation == "-":
        result = num1 - num2
    elif operation == "*":
        result = num1 * num2
    elif operation == "/":
        operation = num1 / num2
    else:
        print("Unknown operation")
        continue

    print("Result:", result)

    again = input("Do you want to continue? (y/n): ")

    if again == "n":
        break
    


