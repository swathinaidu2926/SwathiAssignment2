try:
    count = int(input("How many numbers? "))

    if count <= 0:
        print("Count must be greater than 0")
    else:
        total = 0
        numbers = []

        for i in range(1, count + 1):
            num = float(input(f"Enter number {i}: "))
            numbers.append(num)
            total += num

        average = total / count
        maximum = max(numbers)
        minimum = min(numbers)

        print("\n=== RESULTS ===")
        print("Sum:", total)
        print("Average:", round(average, 2))
        print("Maximum:", maximum)
        print("Minimum:", minimum)

except ValueError:
    print("Invalid input")