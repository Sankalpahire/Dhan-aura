
def types_of_transaction():
    while True:
        print("1. Expense")
        print("2. Income")
        print("3. Savings")
        
        try:
            choice = int(input("Select: "))
            if choice == 1:
                return "expense"
            elif choice == 2:
                return "income"
            elif choice == 3:
                return "saving"
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number between 1 and 3.")




def types_of_category():
    while True:
        print("1. Food")
        print("2. Shopping")
        print("3. Housing")
        print("4. Transportation")
        print("5. Bills & Utilities")
        print("6. Health & Medical")
        print("7. Entertainment")
        print("8. Travel")
        print("9. Education & Personal")
        print("10. Financial")
        
        try:
            choice = int(input("Select: "))
            if choice == 1:
                return "Food"
            elif choice == 2:
                return "Shopping"
            elif choice == 3:
                return "Housing"
            elif choice == 4:
                return "Transportation"
            elif choice == 5:
                return "Bills & Utilities"
            elif choice == 6:
                return "Health & Medical"
            elif choice == 7:
                return "Entertainment"
            elif choice == 8:
                return "Travel"
            elif choice == 9:
                return "Education & Personal"
            elif choice == 10:
                return "Financial"
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number between 1 and 10.")


def types_of_payment_method():
    while True:
        print("\n===== PAYMENT METHOD =====")
        print("1. UPI")
        print("2. Credit Card")
        print("3. Cash")
        print("4. Debit Card")
        print("5. Net Banking")
        print("6. Other")
        
        try:
            choice = int(input("Select: "))
            if choice == 1:
                return "UPI"
            elif choice == 2:
                return "Credit Card"
            elif choice == 3:
                return "Cash"
            elif choice == 4:
                return "Debit Card"
            elif choice == 5:
                return "Net Banking"
            elif choice == 6:
                return "Other"
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a number between 1 and 6.")


