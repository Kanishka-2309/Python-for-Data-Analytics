#Q 1 
a = input("Enter the username :" )
b = int(input("Enter the password: "))
if (a == "admin" and b ==2305 ):
    print ("login successful")
else:
    print ("login failed")    
#Q 2
a= int(input("Enter the temp : "))
if(a>=35):
    print("It is hot")
elif(a>=25 and a<35):
    print("It is warm")
else:
    print("It is cold")
#q3 
a = int(input("enter the shopping amt"))
if (a>=5000):
    print ("10%  discount available")
else:
    print ("no discount")   
#q4
a = int(input("enter a number"))
if(a>=1 and a<=100):
    print("inside the range")
else:
    print("outside the range")        
#q5
a = input("enter a character")
if (a=="Y" or a=="y"):
    print("you selected yes")
else:
    print("you selected no") 
#q6
a= int(input("enter the salary"))
b = int(input("enter the rating"))
if (a<50000 or b==5):
    print("eligibe for bonus")
else:
    print("not eligible")
           



