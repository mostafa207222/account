accounts = {}

while True:
    print("\n--- Bank System Menu ---")
    print("1. Add New Account")
    print("2. Search Account")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Edit Account")
    print("6. Show All Accounts")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Enter username: ")
        phone = input("Enter phone number: ")
        balance = float(input("Enter initial balance: "))

        accounts[name] = {"phone": phone, "balance": balance}
        print("Account created successfully!")

    elif choice == "2":
        name = input("Enter username to search: ")
        if name in accounts:
            print("Name:", name)
            print("Phone:", accounts[name]["phone"])
            print("Balance:", accounts[name]["balance"])
        else:
            print("Account not found")

    elif choice == "3":
        name = input("Enter username: ")
        if name in accounts:
            amount = float(input("Enter deposit amount: "))
            accounts[name]["balance"] += amount
            print("Deposit successful")
        else:
            print("Account not found")

    elif choice == "4":
        name = input("Enter username: ")
        if name in accounts:
            amount = float(input("Enter withdraw amount: "))
            if amount <= accounts[name]["balance"]:
                accounts[name]["balance"] -= amount
                print("Withdrawal successful")
            else:
                print("Insufficient balance")
        else:
            print("Account not found")

    elif choice == "5":
        name = input("Enter username to edit: ")
        if name in accounts:
            new_phone = input("Enter new phone number: ")
            accounts[name]["phone"] = new_phone
            print("Phone number updated successfully")
        else:
            print("Account not found")

    elif choice == "6":
        for name, info in accounts.items():
            print("\nName:", name)
            

    elif choice == "7":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")