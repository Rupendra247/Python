user_input = input("enter  which fruit to purchased in range apple , banana, grapes, lemon :")
user1 = int(input("Enter  number of kg to purchase "))
if user_input == "apple" :
    total_price = 1200 * user1
    print(f"The total price for apple is Rs{total_price}")
    
elif user_input == "banana":
    total_price = 1400 * user1
    print(f"The total price for banana is Rs{total_price}")
    
elif user_input == "grapes" :
    total_price = 1500 * user1
    print(f"The total price for grapes Rs {total_price} ")
    
elif user_input == "lemon":
    total_price = 1600 * user1
    print(f"The total price for lemon is Rs {total_price} ")
    
else:
    print("we are out of menue")
x = 5
x = x + 3
print(x)
def f(a , b= []):
    b.append(a)
    return b
print(f(1))
print(f(2))

a = [1,2,3]
b =a 
a += [4]
print(b)

numbers = [1,2,3,4,5]
for i in range(len(numbers)):
    if i%2 == 0:
        del numbers[i]
print(numbers)

def f (x, *args ,**kwargs):
    print(x,args,kwargs)
f(1,2,3,a =4,b =5)