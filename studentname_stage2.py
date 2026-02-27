num1_input = float(input("Enter your first number: "))
num2_input = float(input("Enter your second number: "))
operator_input = input("Enter operator should addition + or subtraction - or multiplication * or division /  () +, -, *, / ): ")


def check_result(num1_input, num2_input, operator_input):
    if operator_input == "+":
        result = num1_input + num2_input
        print("Result =", result)
    elif operator_input  == "-":
        result = num1_input - num2_input
        print("Result =", result)
    elif operator_input == "*":
        result = num1_input * num2_input
        print("Result =", result)
    elif operator_input == "/":
        if num2_input == 0:
            print("Error: Division by zero is not allowed.")
            result = None
        else:
            result = num1_input / num2_input
            print("Result =", result)
    else:
        print("Invalid operator. Please choose or use any one these operators +, -, *, or / only")
        result = None

    if result is not None:
        print("Result =", result)
        if result > 0:
            print("Positive")
        elif result < 0:
            print("Negative")
    else:
        print("Zero")



check_result(num1_input, num2_input, operator_input)
