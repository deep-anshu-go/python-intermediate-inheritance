# Parent Class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def showDetails(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Child Class (Person se inherit kr rhi hai)
class Student(Person):
    def __init__(self, name, age, roll_no):
        super().__init__(name, age)        
        self.roll_no = roll_no

    
    def showStudent(self):
        print(f"Roll No: {self.roll_no}")


# Object creation
s1 = Student("Deepanshu", 21, 101)
s1.showDetails()
s1.showStudent()    