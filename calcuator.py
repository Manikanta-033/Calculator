num1 = int(input("Enter first number:\n"))
cycle=False
import os
while not cycle:

    print(f"+ \n - \n * \n / \n % \n //")
    operator = input("pick any operator :\n")
    num2 = int(input("Enter another number: \n"))
    if operator == "+":
        total = num1 + num2
        print(f"{num1}+{num2}={total}")
    elif operator == "-":
        total = num1 - num2
        print(f"{num1}-{num2}={total}")
    elif operator == "*":
        total = num1 * num2
        print(f"{num1}*{num2}={total}")
    elif operator == "/":
        total = num1 / num2
        print(f"{num1}/{num2}={total}")
    elif operator == "%":
        total = num1 / num2
        print(f"{num1}%{num2}={total}")
    elif operator == "//":
        total = num1 / num2
        print(f"{num1}//{num2}={total}")
    else:
        print("Enter correct operator")
    play_again=input(f"Enter y to continue calculation with {total} or n to calculate with new number or x to exit :").lower()
    if play_again == "y":
        num1=total
        cycle=False
        os.system('cls2')
    elif play_again == "n":
        num1 = int(input("Enter first number:\n"))
        cycle=False
    elif  play_again == "x":
        cycle=True



