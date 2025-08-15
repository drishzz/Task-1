    #----TASK 2---#

print("COD-SOFT")
def calculator():
    print("Simple Calculator")

    num1 = float(input("Enter the first number: "))
    num2 = float(input("Enter the second number: "))
    print("Choose operation (+,-,*,/): ")
    operation = input("Enter operation(+,-,*,/): ")


    if operation == "+":
        result = num1 + num2
        print(f"Result: {num1} + {num2} = {result}")

    elif  operation == "-":
        result = num1 - num2
        print(f"Result: {num1} - {num2} = {result}")

    elif  operation == "*":
        result = num1 * num2
        print(f"Result: {num1} * {num2} = {result}")

    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
            print(f"Result: {num1} / {num2} = {result}")
        else:
            print("Error : Divison by zero is not allowed.")

    else:
        print("Invalid choice!")
        

calculator()


