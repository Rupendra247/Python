num1 = int(input('enter a number:'))
num2 = int(input('enter a number:'))
operator = input('enter which operator:')
if operator == '+':
    print('sum of number is:', num1+num2)
elif operator == '-':
    print('subtract number is:', abs(num1-num2))
elif operator=='*':
    print('multification of number is', num1*num2)
elif operator=='/':
    print('division number is' ,num1/num2)
else:
    print('invalid')
     