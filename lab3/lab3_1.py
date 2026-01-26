import math

num = int(input("Enter a number: "))

if num < 2:
    print("Number must be greater than 2")
else:
    divisors = []
    for i in range(2, int(math.sqrt(num)) + 1):
        if num % i == 0 :
            divisors.append(i)
    if  len(divisors) == 0 :
        print(f'{num} is prime')
        
    else: 
        print(f'{num} is not prime')
        print(f'Divisors: {divisors}')