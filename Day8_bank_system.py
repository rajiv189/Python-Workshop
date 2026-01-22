# class bankAccount:
#  def __init__(self,account_name,balance=0):
#   self.account_name=account_name
#   self.__balance=balance

# def showBalance(self):
#  print(f'Hi{self.account_name},Your balance is{self.__balance}')


# def deposit(self,amount):
#  self.__balance+= amount
#  self.showBalance()


#  def withdraw(self,amount):
#   if amount> self.__balance:
#    print('Insufficient balance!!')
#    return
#   self.__balance-=amount
#   self.showBalance()

# siddharthBank=bankAccount('Rajiv Yadav')
# print(siddharthBank.showbalance()) 
# siddharthBank.showBalance()
# siddharthBank.deposit(3000)
# siddharthBank.withdraw(2000)
# siddharthBank.withdraw(200)
# siddharthBank.showBalance()



class BankAccount:
    def __init__(self, account_name, balance=0):
        self.account_name = account_name
        self.__balance = balance

    def showBalance(self):
        print(f'Hi {self.account_name}, Your balance is {self.__balance}')

    def deposit(self, amount):
        self.__balance += amount
        self.showBalance()

    def withdraw(self, amount):
        if amount > self.__balance:
            print('Insufficient balance!!')
            return
        self.__balance -= amount
        self.showBalance()

# Create an instance of BankAccount
siddharthBank = BankAccount('Rajiv Yadav')

# Show the balance
siddharthBank.showBalance()

# Deposit money
siddharthBank.deposit(3000)

# Withdraw money
siddharthBank.withdraw(2000)
siddharthBank.withdraw(2000)

# Show the balance again
siddharthBank.showBalance()
