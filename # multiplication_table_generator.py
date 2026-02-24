try:
    number = int(input("Enter number: "))
    end_range = int(input("Enter range (end): "))

    if end_range <= 0:
        print("Range must be greater than 0")
    else:
        print("\nMultiplication Table of", number)
        for i in range(1, end_range + 1):
            print(number, "x", i, "=", number * i)

except ValueError:
    print("Invalid input")