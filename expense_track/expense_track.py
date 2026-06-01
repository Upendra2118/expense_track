# 📌 Expense Tracker Project

def add_expense():
    date = input("Enter date (YYYY-MM-DD): ")
    category = input("Enter category (Food, Travel, Shopping, etc.): ")
    amount = input("Enter amount: ")

    with open("expenses.txt", "a") as file:
        file.write(f"{date},{category},{amount}\n")

    print("✅ Expense added successfully!")

def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

            if not expenses:
                print("No expenses found.")
                return

            print("\n--- Expense List ---")
            for line in expenses:
                date, category, amount = line.strip().split(",")
                print(f"Date: {date} | Category: {category} | Amount: ₹{amount}")

    except FileNotFoundError:
        print("⚠️ No expense file found. Add an expense first!")

def total_expenses():
    try:
        with open("expenses.txt", "r") as file:
            expenses = file.readlines()

        total = sum(float(line.strip().split(",")[2]) for line in expenses)
        print(f"\n💰 Total Expenses: ₹{total}")

    except FileNotFoundError:
        print("⚠️ No expense file found. Add an expense first!")

# 🔁 Main Menu Loop
while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        total_expenses()
    elif choice == "4":
        print("👋 Exiting... Goodbye!")
        break
    else:
        print("Invalid choice. Try again.")
