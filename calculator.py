#!/usr/bin/env python3
# Created by : Adrian student
# Date : 10 th December 2026
# This program asks the user for the sign of the operation
#  as a char and two numbers as floats and then it returns
# the result of doing the operation on the two numbers.


def calculator(sign, first_number, second_number):
    if sign == "+":
        result = first_number + second_number
    elif sign == "-":
        result = first_number - second_number
    elif sign == "*":
        result = first_number * second_number
    elif sign == "%":
        result = first_number % second_number
    else:
        result = first_number / second_number
    return result


# Define function main for inputs
def main():
    # Display a welcoming statement
    print("Welcome to the number calculator .")

    # Get the operator as a string
    sign_as_string = input("Enter the operation you want to perform (+,-,*,%,/) : ")

    # Check if the used has entered a valid operator
    if (
        sign_as_string == "+"
        or sign_as_string == "-"
        or sign_as_string == "/"
        or sign_as_string == "%"
        or sign_as_string == "*"
    ):
        # Get the first number as string
        first_number_str = input("Enter the first number : ")
        # Cast the first number to an integer
        try:
            first_number_float = float(first_number_str)
            # Get the second number as sting
            second_number_str = input("Enter the second number : ")
            # Cast the second number to an integer
            try:
                second_number_float = float(second_number_str)
                # Calculate the corresponding output
                result = calculator(
                    sign_as_string, first_number_float, second_number_float
                )
                # Display the output to user
                print(
                    f"The result of {first_number_float} {sign_as_string} {second_number_float} is {result}"
                )
            except ValueError:
                print(f"{second_number_str} is not a valid number")
        except ValueError:
            print(f"{first_number_str} is not a valid number")
    else:
        print(f"{sign_as_string} is not a recognized operator")


if __name__ == "__main__":
    main()
