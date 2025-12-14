##Constructor is called automatically when class is created

class Student:
    name=" "        #Class variable
    age=0
    def __init__(self,n,a):
        self.name=n     #Instance variable
        self.age=a


    def display(self):
        print(f"Name: {self.name} , Age:{self.age}")

    def greet(self):
       print("Hello i am ", self.name)
    def field(self,f):
        print("i belong to",f)

s1=Student("Yoyo",20)           #constructor
s2=Student("Sree",19)
s1.display()                          #Using the Object--self is automatically passed as s1.
Student.greet(s2)                     #Using the Class Name with Object Passed Manually the first argument (self = s1).

fe=input("Enter your field")
s2.field(fe)

