year = int(input('Enter year : '))
if year % 4 == 0:
    print(f'year {year} is divisible by 4 but not by 100')
    if year % 100 == 0:
        print(f'year {year} is divisible by 100 but not by 400')
        if year % 400 == 0:
            print('Leap year')
        else:
            print('not Leap year')
    else:
        print('Leap year')
else:
    print('Not Leap year')
