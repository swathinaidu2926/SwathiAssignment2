import math

try:
    # Part 1: Check single number
    num = int(input("Enter a number: "))

    if num <= 1:
        print(num, "is NOT a prime number")
    elif num == 2:
        print("2 is a PRIME number")
    else:
        is_prime = True
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            print(num, "is a PRIME number")
        else:
            print(num, "is NOT a prime number")

    # Part 2: Prime numbers in range
    start = int(input("\nEnter start range: "))
    end = int(input("Enter end range: "))

    print("Prime numbers in range:")

    for number in range(start, end + 1):
        if number > 1:
            prime = True
            for i in range(2, int(math.sqrt(number)) + 1):
                if number % i == 0:
                    prime = False
                    break
            if prime:
                print(number, end=" ")

except ValueError:
    print("Invalid input")