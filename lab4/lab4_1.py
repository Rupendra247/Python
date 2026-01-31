def add(a,b):
    return a + b
def subtract(a,b):
    return a - b
def multiply(a,b):
    return a * b
def divide(a,b):
    return a / b
def calculator(num_1 , num_2 , user_input):
    if user_input == '+':
        return f" Result: {num_1} + {num_2} = {add(num1,num2)}"
    elif user_input == '-':
        return f" Result: {num_1} _ {num_2} = {subtract(num1,num2)}"
    elif user_input == '*':
        return f" Result: {num_1} * {num_2} = {multiply(num1,num2)}"
    elif user_input == '/':
        return f" Result: {num_1} / {num_2} = {divide(num1,num2)}"
    else:
        return 'out of option'
num1 = int(input('input number 1: '))
num2 = int(input('input number 2: '))
user = str(input('Select an operator * for multiplication, - for subtraction, + for addition, / for division: '))
result = calculator(num1, num2, user)
print(result)
