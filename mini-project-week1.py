
correct_pin = 1234
balance = 5000


def check_balance():
    print("Available balance:", balance)


def deposit():
    global balance

    amount = float(input("Enter amount to deposit: "))

    if amount > 0:
        balance = balance + amount
        print("Amount deposited successfully")
        print("Updated balance:", balance)
    else:
        print("Enter a valid amount")


def withdraw():
    global balance

    amount = float(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("Enter a valid amount")
    elif amount <= balance:
        balance = balance - amount
        print("Withdrawal successful")
        print("Updated balance:", balance)
    else:
        print("Insufficient balance")


def change_pin():
    global correct_pin

    old_pin = int(input("Enter old PIN: "))

    if old_pin == correct_pin:
        new_pin = int(input("Enter new PIN: "))
        correct_pin = new_pin
        print("The PIN has changed")
    else:
        print("Incorrect old PIN")


def main():
    entered_pin = int(input("Enter your PIN: "))

    if entered_pin == correct_pin:
        print("Login successful")

        choice = 0

        while choice != 5:
            print("\nWelcome to ATM")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Change PIN")
            print("5. Exit")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                check_balance()

            elif choice == 2:
                deposit()

            elif choice == 3:
                withdraw()

            elif choice == 4:
                change_pin()

            elif choice == 5:
                print("Thank you for using our ATM. Exiting...")

            else:
                print("Invalid choice. Please try again.")

    else:
        print("Invalid PIN")


main()
