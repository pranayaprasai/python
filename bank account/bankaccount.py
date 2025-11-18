class BalanceException(Exception):
    pass

class bankAccount:
    def __init__(self,initialAmount,accName):
        self.balance=initialAmount
        self.name=accName
        print(f'\nAccount {self.name} created.\nbalance=${self.balance:.2f}')

    def getbalance(self):
        print(f'\n Account:{self.name} \nbalance=${self.balance:.2f}')

    def deposit(self,amount):
        self.balance=self.balance+amount
        print(f'\nDeposit complete.\n')
        self.getbalance() 

    def viableTrans(self,amount):
        if self.balance>=amount:
            return
        else:
            raise BalanceException(f'sorry {self.name}\n')
        
    def withdraw(self,amount):
        try:
            self.viableTrans(amount)
            self.balance=self.balance-amount
            print(f'withdrawn')
            self.getbalance()
        except BalanceException as Error:
            print(f'withdraw not possible:{Error}')

    def transferAmount(self,amount,account):
        try:
            print('\n******\n beggining transfer🚀🚀')
            self.viableTrans(amount)
            self.withdraw(amount)
            account.deposit(amount)
            print(f'transferred from {self.name} to {account.name}')
            self.getbalance()
        except BalanceException as E:
            print(f'not possible to transfer{E}')

class intrestAccount(bankAccount):
    def deposit(self, amount):
        self.balance=self.balance+(amount*1.05)
        print('\nDeposit complete')
        self.getbalance()

class savingsAccount(intrestAccount):
    def __init__(self, initialAmount, accName):
        super().__init__(initialAmount, accName)
        self.fee=5

    def withdraw(self, amount):
        try:
            self.viableTrans(amount+self.fee)
            self.balance=self.balance-(amount+self.fee)
            print('\nwithdraw complete')
            self.getbalance()
        except BalanceException as error:
            print(f'\nerror occured {error}')
            


