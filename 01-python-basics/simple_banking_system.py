def banking_system():
    balance = 0.0

    while True:
        print("\n=== Simple Banking System ===")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            print(f"Current Balance: ₹{balance:.2f}")

        elif choice == "2":
            try:
                amount = float(input("Enter amount to deposit: "))
                if amount > 0:
                    balance += amount
                    print(f"Deposited ₹{amount:.2f}")
                else:
                    print("Amount must be positive.")
            except ValueError:
                print("Invalid amount.")

        elif choice == "3":
            try:
                amount = float(input("Enter amount to withdraw: "))
                if amount > balance:
                    print("Insufficient balance!")
                elif amount <= 0:
                    print("Amount must be positive.")
                else:
                    balance -= amount
                    print(f"Withdrawn ₹{amount:.2f}")
            except ValueError:
                print("Invalid amount.")

        elif choice == "4":
            print("Thank you for using the banking system!")
            break

        else:
            print("Invalid choice.")

banking_system()