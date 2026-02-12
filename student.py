#class-is a blueprint for creating offjects
#objects-is an instance of a class
#objects-attributes and methods
#student attributes:what it has-name,age,course
#method-what it can do
class Student:
    #constructor
    #its autiomatical called when creating an object
    def __init__(self,name,age,course):
        self.name=name
        self.age=age
        self.course=course

    def __str__(self):
        return f'name is {self.name}  age:{self.age} course :{self.course}'
    # a method that returns email
    def getemail(self):
        return f'{self.name}@emobilis.co.ke'
    #a method that displays student name and course
    def display_info(self):
        return f'The student is {self.name} and they are learning {self.course}'
#creating an object
#objectname=classname(values)
student1=Student("mary",17,"MIT")
#another object
student2=Student('kioko',20,"cybersecrity")
print(student1)
print(student2)
#acessing the values
print(student1.name)
print(student1.age)
print(student2.name)
#calling the getemail()
print(student1.getemail())
print(student2.getemail())
#calling the display_info()
print(student1.display_info())
print(student2.display_info())

