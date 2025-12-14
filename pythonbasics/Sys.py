""""
This will get input during the execution time it will not suit for schedulers
a=int(input("Enter a:"))
"""


import sys
""""
This is used in schecduler where we will input while running the file

this is when number arg mentioned is not given
false: when sys.py yoyo only filename and first name 
True: when sys.py yoyo k num of arg is not equal to 2 it has filename,first name,last name

if len(sys.argv)==2:
    print("Requires two arg first and last name:")
    sys.exit()
 """
fullname=sys.argv[1]
lastname=sys.argv[2]

email=fullname.lower().replace(" ",".")+lastname +"@gmail.com"

print("Email:",email)