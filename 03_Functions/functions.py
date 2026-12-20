# #1
# def greet():
#     print("kanishka")
# greet()
# #2
# def calculate_area(a,b):
#     print(a*b)
# calculate_area(10,20)
# #3
# def celsius_to_fahrenheit():
#     value = int(input("enter the celsius"))
#     result = value* 9/5 
#     fahren = result + 32
#     print(fahren)
# celsius_to_fahrenheit()
# #4
# def employee_details(a,b,c):
#     print(a,b,c)
# employee_details("kanishka","ind102","data scientist")
# #5
# def simple_interest(a,b,c):
#     print("simple interest:",(a*b*c)/100)
# simple_interest(10,20,2)
# #6
# def check_age():
#     a = int(input("enter your age"))
#     if a<=13:
#         print("child")
#     elif 13<=a and a<=19:
#         print("teen")
#     elif 20<=a and a<=59:
#         print("ADULT")
#     elif a>=60:
#         print ("senior")
#     else:
#         print("")
# check_age()   
# #7
# def compare_numbers():
#     a = int(input("enter 1st no."))
#     b = int(input("enter 2nd no."))
#     if a>b:
#         print (a," is greater than  ",">",b)
#     elif b>a :
#         print (b,"is greater than  ",">",a)
#     else:
#         print ("equal")
# compare_numbers()
# #8
# def bill_category(a):
#     if a<100 :
#         return  "low"
#     elif 100<=a<=300:
#         return "normal"
#     elif a>300:
#         return "high"
# bill = int(input("enter the category no.:"))
# print (bill_category(bill))   
#9
# def login_check(a,b):
#     correct_username = "kanishka"
#     correct_password = 2305 
#     if a == correct_username and b == correct_password :
#         return "login successful"
#     else:
#         return "invalid login"       
# username = input("enter the username")
# password = int(input("enter the password"))
# print(login_check(username , password))
#10
# def calculate_discount(a):
#     if a>=10000 :
#         return "20% discount"
#     elif 5000<=a<=9999:
#         return "10% discount"
#     elif a<=5000:
#         return "no discount"
# amt  = int(input("enter amount"))
# print(calculate_discount(amt))
# #11
# def display_numbers(n):
#     for i in range(1,n+1) :
#         print(i)
# a = int(input("enter a no."))
# print(display_numbers(a))
#12
# def calculate_sum(n):
#     count = 0 
#     for i in range (1,n+1):
#         count = count + i 
#     return count
# a = int(input("enter a no."))
# print(calculate_sum(a))
#13
# def multiplication_table(n):
#     multi = 1 
#     for i in range (1,n+1):
#         multi = multi*i
#     return multi
# a = int(input("enter a no."))
# print(multiplication_table(a))
#14
# def count_characters(n):
#     count = 0 
#     for i in range (len(n)):
#         count = count + 1
#     return count 
# a = input("enter strings")
# print(count_characters(a))
#15
# def total_expenses(n):
#     total = 0 
#     for i in n:
#         total = total + i 
#     return total
# a = [int(x) for x in input("enter the expenses").split()]
# print(total_expenses(a))
#16
# def analyze_numbers (n):
#     for i in n :
#         if i<0:
#             print ("negative")
#         elif i == 0 :
#             print ("zero")    
#         else:
#             print ("positive")
# a = [int(x) for x in input("enter  no.").split()]
# (analyze_numbers(a))
#17
# def student_result(n):
#     for i in n :
#         if i>=75:
#             print("distinction")
#         elif i >= 35 :
#             print("pass")
#         else:
#             print("fail")
# a =[ int(x)for x in input("enter yoyr marks").split()]
# student_result(a)

