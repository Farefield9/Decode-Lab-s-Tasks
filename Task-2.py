# EXPENSE TRACKER

expenses = []

while True:
    print("\n===== EXPENSE TRACKER =====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. Show Total Expense")
    print("4. Show Average Expense")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "1":
        try:
            amount = float(input("Enter expense amount: ₹"))
            expenses.append(amount)
            print("Expense added successfully!")
        except ValueError:
            print("Please enter a valid amount.")

    elif choice == "2":
        if not expenses:
            print("No expenses recorded.")
        else:
            print("\nExpenses:")
            for i, amount in enumerate(expenses, start=1):
                print(f"{i}. ₹{amount:.2f}")

    elif choice == "3":
        total = sum(expenses)
        print(f"\nTotal Expense = ₹{total:.2f}")

    elif choice == "4":
        if not expenses:
            print("No expenses available.")
        else:
            average = sum(expenses) / len(expenses)
            print(f"Average Expense = ₹{average:.2f}")

    elif choice == "5":
        print("Thank you for using Expense Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
