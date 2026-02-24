

try:
    age = int(input("Enter age: "))
    day = input("Enter day of week: ").strip().lower()
    tickets = int(input("Enter number of tickets: "))

    if tickets <= 0:
        print("Number of tickets must be greater than 0")
    else:
        # Base price based on age
        if age < 3:
            base_price = 0
        elif 3 <= age <= 12:
            base_price = 150
        elif 13 <= age <= 59:
            base_price = 300
        else:
            base_price = 200

        total_base = base_price * tickets

        # Day discount
        if day in ["friday", "saturday", "sunday"]:
            discount = total_base * 0.20
        else:
            discount = 0

        final_amount = total_base - discount

        print("\n=== TICKET BILL ===")
        print("Base Price per Ticket: ₹", base_price)
        print("Total Base Amount: ₹", total_base)
        print("Discount: ₹", round(discount, 2))
        print("Final Amount: ₹", round(final_amount, 2))

except ValueError:
    print("Invalid input")