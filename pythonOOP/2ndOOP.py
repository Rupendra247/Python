# always used className. to access statics variable acess by using class name from inside and outside the class
# instane variable used self 

class Person:
    school_name = 'sunway'  # this is statics variable , class variable
    school_address = 'maitidevi'
    def __init__(self,fn,ln,a):
        self.first_name = fn   #this 3 variable are called instance variable
        self.last_name = ln
        self.age = a
p = Person('ram' , 'hari' , 25)
print(p.first_name)
print(Person.school_name  )
        