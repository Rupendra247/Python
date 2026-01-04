try: # so introduce try
    user_input = int(input('enter a number:')) #if user input string the code result error user do not know what happen
    print(user_input)
except ValueError:
    print('invalid input')