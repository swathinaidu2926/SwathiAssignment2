try:
    total_bill = float(input("Enter total bill amount: "))
    number_of_people = int(input("Enter number of people: "))
    tax_percentage = float(input("Enter tax percentage: "))
    tip_percentage = float(input("Enter tip percentage: "))

    if number_of_people <= 0:
        print("Number of people must be greater than 0")
    else:
        tax_amount = total_bill * tax_percentage / 100
        bill_after_tax = total_bill + tax_amount
        tip_amount = bill_after_tax * tip_percentage / 100
        total_amount = bill_after_tax + tip_amount
        amount_per_person = total_amount / number_of_people

        print("\n=== BILL BREAKDOWN ===")
        print("Subtotal: ₹", round(total_bill, 2))
        print("Tax Amount: ₹", round(tax_amount, 2))
        print("After Tax: ₹", round(bill_after_tax, 2))
        print("Tip Amount: ₹", round(tip_amount, 2))
        print("Total Bill: ₹", round(total_amount, 2))
        print("Per Person: ₹", round(amount_per_person, 2))

except ValueError:
    print("Invalid input")