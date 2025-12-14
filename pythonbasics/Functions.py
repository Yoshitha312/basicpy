#               FUNCTIONS

#function declaration and calling
'''
def greet():
    print("Welcome!!")
greet()

##Welcome!!
'''

#function with argument
'''
def greet(name):
    print(f"Welcome {name}")

n = input("Enter your name:")
greet(n)

##Enter your name:Yoshitha
Welcome Yoshitha
'''

#function with return
'''
def sum(a,b):
    return a+b

result=sum(2,3)
print(result)

##5
'''

#calling a function in test.py here

'''
#from filename import func name
from test import add

result=add(3,4)
print(result)

##7
'''

#passing any number of arguments by *args

'''
def add(*args):
    total=0
    for n in args:
        total+=n
    return total
result=add(1,2,3)
print(result)

##6
'''

#passing key value pair to func using **kwargs

def profile(**kwargs):
    print("My Profile")
    for key,val in kwargs.items():
        print(f"{key} : {val}")

profile(name="yoyo",age=20,job="Student")

##My Profile
#name : yoyo
#age : 20
#job : Student
