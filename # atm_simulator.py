

balance = 10000

while True:
    print("\n=== ATM SIMULATOR ===")
    print("1. Check Balance")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("Current Balance: ₹", balance)

    elif choice == "2":
        try:
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                balance += amount
                print("Deposit successful!")
                print("Updated Balance: ₹", balance)
            else:
                print("Invalid deposit amount")
        except ValueError:
            print("Invalid input")

    elif choice == "3":
        try:
            amount = float(input("Enter amount to withdraw: "))
            if amount <= 0:
                print("Invalid withdrawal amount")
            elif balance - amount < 500:
                print("Minimum balance of ₹500 must remain")
            elif amount > balance:
                print("Insufficient balance")
            else:
                balance -= amount
                print("Withdrawal successful!")
                print("Updated Balance: ₹", balance)
        except ValueError:
            print("Invalid input")

    elif choice == "4":
        print("Thank you for using ATM")
        break

    else:
        print("Invalid choice")