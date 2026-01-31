# inheritance Example 
class Employee:
    def __init__(self,fn,ln,age):
        self.first_name = fn
        self.last_name = ln 
        self.age = age 
    
class FullTimeEmployee(Employee): 
    def __init__(self,fn, ln,age,title):
        super().__init__(fn,ln,age)
        self.title = title
    
f = FullTimeEmployee("John","Doe",30,"Software Engineer")
print(f.first_name)  # Output: John
print(f.title)  # Output: Software Engineer

class PartTimeEmployee(Employee):
    def __init__(self,fn,ln,age,hourly_rate):
        super().__init__(fn,ln,age)
        self.hourly_rate = hourly_rate
p = PartTimeEmployee("Jane","Smith",25,20)  
print(p.last_name)  # Output: Smith
print(p.hourly_rate)  # Output: 20



# Multi-level Inheritance Example
class Person:
    def __init__(self, name):
        self.name = name
class Student(Person):
    def __init__(self, name, student_id):
        super().__init__(name)
        self.student_id = student_id            
class GraduateStudent(Student):
    def __init__(self, name, student_id, thesis_title):
        super().__init__(name, student_id)
        self.thesis_title = thesis_title
g = GraduateStudent("Alice", "S123", "AI Research")
print(g.name)  # Output: Alice
print(g.thesis_title)  # Output: AI Research


# Hierarchical Inheritance Example

class Animal:
    def speak(self):
        return "Animal speaks"
class Dog(Animal):
    def speak(self):
        return "Woof!"
class Cat(Animal):
    def speak(self):
        return "Meow!"
dog = Dog()
cat = Cat()
print(dog.speak())  # Output: Woof!         
print(cat.speak())  # Output: Meow! 



# Hybrid Inheritance Example    
class Vehicle:
    def start(self):
        return "Vehicle started"
class Car(Vehicle):
    def drive(self):
        return "Car is driving"
class Boat(Vehicle):
    def sail(self):
        return "Boat is sailing"
class AmphibiousVehicle(Car, Boat):     
    def operate(self):
        return "Amphibious vehicle operating on land and water"


amphibious = AmphibiousVehicle()
print(amphibious.start())  # Output: Vehicle started    
print(amphibious.drive())  # Output: Car is driving
print(amphibious.sail())  # Output: Boat is sailing
print(amphibious.operate())  # Output: Amphibious vehicle operating on land
# and water and water           
