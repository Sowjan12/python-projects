class ATM:
    def __init__(self, balance=0):
        self.balance = balance

    def check_balance(self):
        print(f"\n💰 Current Balance: ₹{self.balance}")

    def deposit(self):
        try:
            amount = float(input("Enter amount to deposit: ₹"))
            if amount <= 0:
                raise ValueError("Deposit amount must be greater than zero")
            self.balance += amount
            print(f"✅ ₹{amount} deposited successfully")

        except ValueError as e:
            print("Error:", e)

    def withdraw(self):
        try:
            amount = float(input("Enter amount to withdraw: ₹"))
            if amount <= 0:
                raise ValueError("Withdrawal amount must be greater than zero")
            if amount > self.balance:
                raise Exception("Insufficient balance")
            self.balance -= amount
            print(f"✅ ₹{amount} withdrawn successfully")

        except ValueError as e:
            print("Invalid input:", e)
        except Exception as e:
            print("Error:", e)

    def start(self):
        while True:
            print("\n--- ATM Menu ---")
            print("1. Check Balance")
            print("2. Deposit")
            print("3. Withdraw")
            print("4. Exit")

            try:
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Please enter a valid number")
                continue

            if choice == 1:
                self.check_balance()
            elif choice == 2:
                self.deposit()
            elif choice == 3:
                self.withdraw()
            elif choice == 4:
                print("🙏 Thank you for using ATM")
                break
            else:
                print("Invalid choice")


if __name__ == "__main__":
    atm = ATM(1000)   # Initial balance
    atm.start()
