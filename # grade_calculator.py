try:
    mark1 = float(input("Enter marks for Subject 1: "))
    mark2 = float(input("Enter marks for Subject 2: "))
    mark3 = float(input("Enter marks for Subject 4: "))
    mark4 = float(input("Enter marks for Subject 4: "))
    mark5 = float(input("Enter marks for Subject 5: "))

    total = mark1 + mark2 + mark3 + mark4 + mark5
    percentage = total / 5

    print("\n=== RESULT ===")
    print("Total Marks:", total, "/ 500")
    print("Percentage:", round(percentage, 2), "%")

    if percentage >= 90:
        grade = "A+ (Outstanding)"
    elif percentage >= 80:
        grade = "A (Excellent)"
    elif percentage >= 70:
        grade = "B (Good)"
    elif percentage >= 60:
        grade = "C (Average)"
    elif percentage >= 50:
        grade = "D (Pass)"
    else:
        grade = "F (Fail)"

    if mark1 >= 40 and mark2 >= 40 and mark3 >= 40 and mark4 >= 40 and mark5 >= 40:
        result = "Pass"
    else:
        result = "Fail"

    print("Grade:", grade)
    print("Result:", result)

except ValueError:
    print("Invalid input! Please enter numeric values only.")