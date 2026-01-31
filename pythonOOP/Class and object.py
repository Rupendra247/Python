# class = blueprint of an object
# object = isinstance of a class

class Person:
    def __init__(self):  #Dunder Method
        self.first_name = 'hari'
        self.last_name = 'hariiii'
        self.age = 25

# a = reference variable
a = Person('ramesh', 'hari',25)
b = Person('shayam', 'haridon',22)
print(a)

# accessing class properties outside the class
a.first_name = 'ramesh'
print(a.first_name,a.last_name,a.age)