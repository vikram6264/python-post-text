class Bankaccount:
    __balance = 10000
    def deposit(self,amount):
        self.addamount = amount
        self.__balance+=amount
        print(f"add amount = {self.addamount}")

    def withdraw(self,amount):
        self.withdrawamount = amount
        self.__balance-=amount
        print(f"withdraw amount = {self.withdrawamount}")

    def get_balance(self):
        print(f" balance = {self.__balance}")        

obj1 = Bankaccount()
obj1.deposit(1000)
obj1.get_balance()
obj2 = Bankaccount()
obj2.withdraw(500)

obj2.get_balance()


