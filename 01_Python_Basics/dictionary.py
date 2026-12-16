#1
# emp_details = {"name": "kanishka","department":"data scientist","emp_id":"swe235","joining year":2027}
# print (emp_details)
# print (emp_details["department"],emp_details["joining year"])
#2
# product = {"name":"violin","category":"3rd","price":11000,"quantity":20}
# print(product.values())
#3
# dict1 = {"kanishka":8368185225,"nalini":739270213,"ravi":698672921}
# for i in dict1 : 
#     print (i,"-",dict1[i])
#8
# inventory ={"jawa":3,"royal enfield":12,"R15":10,"xtreme":8,"pulser":0,"activa":2,"yamaha RX 100":1}
# for i in inventory:
#     qty = inventory[i]
#     if qty ==0 :
#         print (i,"out of stock")
#     elif qty==1 and qty<10 :
#         print (i,"low stock")
#     else:
#         print(i,"avaiable")
#9
emp = {"kanishka":"manager","varsha":"admin","swathi":"employee"}
for i in emp.keys():
    username = input("enter the username = ")
    role = i
    if username== "kanishka":
        print(username,"-","they can access data")
        break
    elif username == "varsha":
        print(username,"-","they can access limited dat")
        break  
    else:
        print(username,"-","they cannot access any type of data")
else:
    print("username not found")