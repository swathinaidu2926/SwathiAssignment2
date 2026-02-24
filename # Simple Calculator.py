

try:
    num1 = float(input())
    num2 = float(input())

    print("Addition:", num1 + num2)
    print("Subtraction:", num1 - num2)
    print("Multiplication:", num1 * num2)

    if num2 != 0:
        print("Division:", num1 / num2)
        print("Modulus:", num1 % num2)
    else:
        print("Division: Not possible")
        print("Modulus: Not possible")

    print("Exponentiation:", num1 ** num2)

except:
    print("Invalid input")