class BankAccount:
    def __init__(self,balance:float,acc_number:int):
        self.balance = balance
        self.acc_number = acc_number
    def get_account(self) -> int: 
        return self.acc_number
    
    def get_balance(self) -> float: 
        return self.balance
    
    def deposit(self,amount) -> None: 
        if amount > 0:
            self.balance += amount

    def widthdraw(self,amount) -> None: 
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
        else:
            print('insufficient amount')

    def transfer(self,amount:float, acc : 'BankAccount') -> None:
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            acc.balance += amount
        else:
            print("Transfer failed")
    
    





