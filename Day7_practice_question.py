class BankAccount:
    def __init__(self, account_holder, initial_balance):
        self.account_holder = account_holder
        self.balance = initial_balance

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"Insufficient funds for {self.account_holder}.")
        else:
            self.balance -= amount
            print(f"{self.account_holder} has withdrawn {amount}. New balance is {self.balance}.")

    def display_balance(self):
        print(f"{self.account_holder} has a balance of {self.balance}.")

# Create two person accounts
person1_account = BankAccount("Rajiv", 1000)
person2_account = BankAccount("PuriG", 1500)

# Display initial balances
person1_account.display_balance()
person2_account.display_balance()

# for withdrawals
person1_account.withdraw(200)  # Rajiv withdraws 200
person2_account.withdraw(300)  # PuriG withdraws 300

# Display balances after withdrawals
person1_account.display_balance()
person2_account.display_balance()

#attempting another time
person1_account.withdraw(200)
person2_account.withdraw(600)


