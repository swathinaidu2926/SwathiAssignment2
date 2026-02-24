

try:
    year = int(input("Enter a year: "))

    if year <= 0:
        print("Invalid year")
    else:
        if (year % 4 == 0) and (year % 100 != 0 or year % 400 == 0):
            print(year, "is a LEAP year")
            print("Reason: Divisible by 4 and (not divisible by 100 unless divisible by 400)")
        else:
            print(year, "is NOT a leap year")
            print("Reason: Does not satisfy leap year conditions")

except ValueError:
    print("Invalid input")