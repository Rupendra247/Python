                         # Function
#special notes:
         # use of return and print
         # we use print only to display 
        # we use return if we have to use the value of function again and again

# def add():
#     print('hello world') # this doesnot print anything we have to call the function
# add() # now print hello world 
                         #Positional Aguments
# def greet(name,age):
#     print(f'hello {name} your age is {age}')
# greet ('ram' , 20)

# def greet(name,age):
#     print(f'hello {name} your age is {age}')
# greet ( 20, 'ram' )     # what if i replace the vlaue this print hello 20 your age is ram

                       #keyword Agrument
# so to solve the problem we use keyword agreement as
# greet(age=20,name='ram') # this automatically takes according to assigned value
                          
                       # Default Agrument 
# def bank_account (name, sex , balance=0):  # this means balance is put 0 as default value
# def greet(name="Guest"):
#     print(f"Hello {name}")

# greet()        # Uses default value
# greet("Ram")   # Overrides default value

                       #Variable-Length Arguments
# Sometimes we do not know how many arguments will be passed.
# def add_function(*args):
#     return sum(args)
# print(add_function(1,2,3,4,5))   # *args always ccepts multiple positional arguments as a tuple

# def a (**kwargs):
#     return(kwargs)
# print(a(name='ram',age = 20, sex='male'))


# def a(**kwargs):
#     for keys ,value in kwargs.items():
#        print(f'{keys} :{value}')
# a(name='ram',age = 20, sex='male')



                           # Question 1 
# # write a function that takes a number as paramater and print wether that number is even or odd
# def num(a):
#     if a % 2 == 0:
#         print(f'{a} number is even')
#     else:
#         print(f'{a} number is odd')
# user_input = int(input('enter a number'))
# num(user_input)

                              # Question 2
# write a function that takes a number as paramater and return true  wether that number is even else return false if number is  odd
# def num(a):
#     if a % 2 == 0:
#         return True
#     else:
#         return False
# user_input = int(input('enter a number'))
# num(user_input)

                                  # Question 3
# write a [ program that takes parameter and returns the first vowel present in the string and print it outside a function]
# v = ('a','e','i','o','u')
# def vowel(text):
#     for char in text:
#         if char in v:
#             return char  # for returning the single vowel
#               print() # for returning total vowel letter
# user_input = input('enter a string').lower()
# print(vowel(user_input))

                                 # Question 4

# v = ('b', 'c', 'd', 'f', 'g', 'h', 'j', 'k', 'l', 'm', 'n', 'p', 'q', 'r', 's', 't', 'v', 'w', 'x', 'y', 'z')
# def vowel(text):
#     for char in text:
#         if char in v:
#             return char # this return the first consonent and stop the code loop 
#            # print(char)   # this doesnot print single output 
# user_input = input('enter a string :').lower()
# print(vowel(user_input))
  
                            # Question 4   
   # find the maximun number 
                                
# def maximum_number(num):
#     return max(num)     
# user_input = int(input('enter number: '))
# print(maximum_number(user_input))

def find_minimum():
    user_input = input('enter number separated by spaces':).split()
    num_list = []
    for item in user_input:
        number = float(item)
        num_list.append(number)
    return min(num_list)
result = find_minimum()
print(result)


# user_input =(input('enter a nunber'))
# print(type(user_input))
# def find_minimum():
#     user_input = input('enter number separated by spaces').split()
#     num_list = []
#     for item in user_input:
#         number = float(item)
#         num_list.append(number)
#     return sum(num_list)
# result = find_minimum()
# print(result)





