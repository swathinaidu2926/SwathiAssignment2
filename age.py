try:
    birth_year = int(input("Enter your birth year: "))
    current_year = 2026

    if birth_year > current_year:
        print("Invalid birth year")
    else:
        age_years = current_year - birth_year
        age_months = age_years * 12
        age_days = age_years * 365
        age_hours = age_days * 24
        age_minutes = age_hours * 60
        years_to_100 = 100 - age_years

        print("Current Age:", age_years, "years")
        print("Age in Months:", age_months)
        print("Age in Days:", age_days)
        print("Age in Hours:", age_hours)
        print("Age in Minutes:", age_minutes)

        if years_to_100 > 0:
            print("Years until 100:", years_to_100)
        else:
            print("Already 100 or more")

except ValueError:
    print("Invalid input")