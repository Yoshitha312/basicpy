
class Animal:                    #Parent
    def what(self):
        print("I am Animal")

class Dog(Animal):              #Child class
    def bark(self):
        print("Dog barks")

    #Method Overriding
    def what(self):
        print("I am an pet Animal")

A=Animal()
A.what()
D=Dog()
D.bark()
D.what()

#. Single Inheritance
class Parent:
    def greet(self):
        print("Hello")

class Child(Parent):
    def display(self):
        print("Child class")

c = Child()
c.greet()
c.display()

#Multilevel Inheritance
class A:
    def methodA(self):
        print("A")

class B(A):
    def methodB(self):
        print("B")

class C(B):
    def methodC(self):
        print("C")

obj = C()
obj.methodA()
obj.methodB()
obj.methodC()

#Multiple Inheritance
class A:
    def featureA(self):
        print("Feature A")

class B:
    def featureB(self):
        print("Feature B")

class C(A, B):
    pass

obj = C()
obj.featureA()
obj.featureB()

#Hierarchical Inheritance
class Parent:
    def show(self):
        print("Parent")

class Child1(Parent):
    def show1(self):
        print("Child1")

class Child2(Parent):
    def show2(self):
        print("Child2")

#Hybrid Inheritance
class A:
    def show(self):
        print("A")

class B(A):
    pass

class C(A):
    def show(self):
        print("C")

class D(B, C):
    pass

d = D()
d.show()  # Output: C