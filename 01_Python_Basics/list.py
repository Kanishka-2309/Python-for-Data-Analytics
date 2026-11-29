#1
stu_name = ["kanishka","simba","swathi","varsha","guggi"]
print(stu_name)
print("1st student",stu_name[0])
print("last student",stu_name[-1])
#2
price = [100,50,23,33,22,24]
print(len(price))
print(price[2])
#3
sales =[["monday - 55000"],["tue- 43222"],["wed -7866"],["thur-7856"],["fri -45426"],["sat - 72981"],["sun - 56828"]]
for i in sales:
    print(i)
#4
salary =[20000,23000,343333,23234,44244,23434,13233,24343]
for i in salary:
    print((i+5000),"increment")
#5
value = [383839,73872,83983,79827,96323,836983]
total = 0 
for i in value:
    total = total + i 
print ("6 month expenses",total)
#6
marks = [78,34,34,35,67,45,46,46,6,45]
for i in marks:
    print (i)
#7
qunts = ["cream - 65","soap-70","guitar - 10","piano - 79","drum - 76","flute-87","base - 5","sitar - 19 "]
total = 0
for i in qunts:
    qty = int(i.split("-")[1])
    total = total + qty
print ("total qunts",total)
#8
sale_id = [123,124,125,126,127,128,129,139,134,234,239,456,675,854,346]
even_id = []
odd_id =[]
for i in sale_id:
    if (i%2==0):
        even_id.append(i)
    else :
        odd_id.append(i)
print("even",even_id)
print("odd",odd_id)
#9
stu_marks = [23,34,45,67,69,56,45,49,33,87]
for i in stu_marks :
    if i>=75  :
        print("distinction")
    elif 40<=i>=74 :
        print("pass")
    else:
        print ("fail")
#11
num = [11,0,-1,23,-43,43]
for i in num :
    if i < 0 :
        print ("positive")
    elif i > 0 :
        print ("negative")
    elif i == 0:
        print ("zero")
    else: 
        print ("invalid") 
#13
voter_age = [23,12,18,89,19]
for i in voter_age :
    if i >=18 :
        print ("eligible to vote")
    else:
        print ("not eligible")










    