user_name = input('input enter your Name: ')
balance = 1000
while True:
    print('-----------menu-----------')
    print('Option 1: Make a Deposit')
    print('Option 2: Make a Withdrawal')
    print('Option 3: Obtain a Balance')
    print('Option 4: Quit')
    choice =  input('enter you option from menue: ')
    if choice == '1':
        amount = int(input('enter amount to deposite: '))
        if amount > 0:
            balance = balance + amount
            print('Amount Deposite Successfuly')
        else:
            print('invalid amount')
    elif choice == '2':
        amount = int(input('Enter amount to Withdrawal: '))
        if amount < 1000:
            balance = balance - amount
            print('Amount widthdraw Successfuly')
        else:
            print('insufficent Balance')
    elif choice == '3':
        print(f"Balance is: {balance}")
    elif choice == '4' or choice == 'Q' or choice == 'q':
        print('Thank you Visit Again')
        break
    else:
        print('Enter proper option from the menue')