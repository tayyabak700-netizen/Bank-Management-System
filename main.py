from bank import Bank


def menu():
    print("\n" + "=" * 45)
    print("      🏦 BANK MANAGEMENT SYSTEM")
    print("=" * 45)
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Show Account Details")
    print("5. Update Account Details")
    print("6. Delete Account")
    print("7. Exit")
    print("=" * 45)


def main():
    bank = Bank()

    while True:
        menu()

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            bank.create_account()

        elif choice == "2":
            bank.deposit_money()

        elif choice == "3":
            bank.withdraw_money()

        elif choice == "4":
            bank.show_details()

        elif choice == "5":
            bank.update_details()

        elif choice == "6":
            bank.delete_account()

        elif choice == "7":
            print("\n👋 Thank you for using Bank Management System.")
            print("Good Bye!")
            break

        else:
            print("\n❌ Invalid Choice! Please try again.")

        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()