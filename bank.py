from database import Database
from utils import Utils


class Bank:

    def __init__(self):
        self.users = Database.load_data()


    def find_user(self, account_no, pin):
        for account in self.users:
            if account["account_no"] == account_no and account["pin"] == pin:
                return account
        return None


    def create_account(self):

        print("\n===== Create Account =====")

        name = input("Enter Name: ").strip()
        age = int(input("Enter Age: "))
        email = input("Enter Email: ").strip()
        pin = input("Create 4-digit PIN: ").strip()

        if age < 18:
            print("You must be at least 18 years old.")
            return

        if not Utils.validate_email(email):
            print("Invalid Email.")
            return

        if not Utils.validate_pin(pin):
            print("PIN must contain exactly 4 digits.")
            return

        account = {
            "account_no": Utils.generate_account_number(),
            "name": name,
            "age": age,
            "email": email,
            "pin": pin,
            "balance": 0
        }

        self.users.append(account)

        Database.save_data(self.users)

        print("\n✅ Account Created Successfully!")

        print(f"Account Number : {account['account_no']}")


    def deposit_money(self):

        print("\n===== Deposit Money =====")

        account_no = input("Enter Account Number: ").strip()
        pin = input("Enter PIN: ").strip()

        user = self.find_user(account_no, pin)
        if user is None:
            print("❌ Invalid Account Number or PIN.")
            return

        try:
            amount = float(input("Enter Deposit Amount: "))

            if amount <= 0:
                print("❌ Amount must be greater than zero.")
                return

            user["balance"] += amount

            Database.save_data(self.users)

            print("\n✅ Deposit Successful!")
            print(f"Current Balance: Rs. {user['balance']}")

        except ValueError:
            print("❌ Please enter a valid amount.")


    def withdraw_money(self):

        print("\n===== Withdraw Money =====")

        account_no = input("Enter Account Number: ").strip()
        pin = input("Enter PIN: ").strip()

        user = self.find_user(account_no, pin)

        if user is None:
            print("❌ Invalid Account Number or PIN.")
            return

        try:
            amount = float(input("Enter Withdrawal Amount: "))

            if amount <= 0:
                print("❌ Amount must be greater than zero.")
                return

            if amount > user["balance"]:
                print("❌ Insufficient Balance.")
                print(f"Available Balance: Rs. {user['balance']}")
                return

            user["balance"] -= amount

            Database.save_data(self.users)

            print("\n✅ Withdrawal Successful!")
            print(f"Remaining Balance: Rs. {user['balance']}")

        except ValueError:
            print("❌ Please enter a valid amount.")


    def show_details(self):

        print("\n===== Account Details =====")

        account_no = input("Enter Account Number: ").strip()
        pin = input("Enter PIN: ").strip()

        user = self.find_user(account_no, pin)

        if user is None:
            print("❌ Invalid Account Number or PIN.")
            return

        print("\n========== ACCOUNT DETAILS ==========")
        print(f"👤 Name           : {user['name']}")
        print(f"🎂 Age            : {user['age']}")
        print(f"📧 Email          : {user['email']}")
        print(f"🏦 Account Number : {user['account_no']}")
        print(f"💰 Balance        : Rs. {user['balance']}")
        print("=====================================")


    def update_details(self):

        print("\n===== Update Account =====")

        account_no = input("Enter Account Number: ").strip()
        pin = input("Enter Current PIN: ").strip()

        user = self.find_user(account_no, pin)

        if user is None:
            print("❌ Invalid Account Number or PIN.")
            return

        print("\nPress Enter to keep old value.\n")

        new_name = input(f"New Name ({user['name']}): ").strip()
        new_email = input(f"New Email ({user['email']}): ").strip()
        new_pin = input("New 4-digit PIN: ").strip()

        if new_name:
            user["name"] = new_name

        if new_email:
            if Utils.validate_email(new_email):
                user["email"] = new_email
            else:
                print("❌ Invalid Email.")
                return

        if new_pin:
            if Utils.validate_pin(new_pin):
                user["pin"] = new_pin
            else:
                print("❌ PIN must contain exactly 4 digits.")
                return

        Database.save_data(self.users)

        print("\n✅ Account Updated Successfully!")


    def delete_account(self):

        print("\n===== Delete Account =====")

        account_no = input("Enter Account Number: ").strip()
        pin = input("Enter PIN: ").strip()

        user = self.find_user(account_no, pin)

        if user is None:
            print("❌ Invalid Account Number or PIN.")
            return

        print("\nAccount Found")
        print(f"Name : {user['name']}")
        print(f"Balance : Rs. {user['balance']}")

        choice = input("\nAre you sure? (Y/N): ").strip().lower()

        if choice != "y":
            print("Account deletion cancelled.")
            return

        self.users.remove(user)

        Database.save_data(self.users)

        print("\n✅ Account Deleted Successfully!")   