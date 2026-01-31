from lab8_1 import BankAccount
 
accounts = []
accounts.append(BankAccount(100,1))
accounts.append(BankAccount(100,2))
for a in accounts:
    a.widthdraw(40)
print('remaining balance after withdraw')

for a in accounts:
    print(f"Account {a.get_account()}: {a.get_balance()}")

for a in accounts:
    a.deposit(20)

print('remaining balance after withdraw')
for a in accounts:
    print(f"Account {a.get_account()}: {a.get_balance()}")

accounts[1].transfer(20,accounts[0])

print("\nBalances after transfer:")
for acc in accounts:
    print(f"Account {acc.get_account()}: {acc.get_balance()}")


