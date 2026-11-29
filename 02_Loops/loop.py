#q1
n=5
for i in range (1,n+1):
    for j in range (1,i+1):
        print("*",end="")
    print() 
#q2
n=5
for i in range (n,0,-1):
    for j in range (1,i+1):
        print("*",end="")
    print()
#q3
for i in range (1,n+1):
    print(" "*(n-i),"*"*(i))
print()    
#4
n=5
for i in range (1,n+1):
    print(" "*(n-i)+"* "*(i))
print()
#5
n=5
for i in range (n,0,-1):
    print(" "*(n-i)+" *"*(i))
print()    
#6
n=5
for i in range (1,n+1):
    print(" "*(n-i)+"* "*(i))
for j in range (n,0,-1):
    print(" "*(n-j)+"* "*(j))    
print()
#7
n=5
for i in  range (1,n+1):  
    for j in range (1,n+1):
        if (i==1 or i==n or j==1 or j==n):
            print("* ",end="")
        else:
            print("  ",end="")    
    print() 
#8
n=5
for i in range (1,n+1):
    for j in range (1,2*n):
        if i==n or i+j==n+1 or j-i==n-1:
            print ("*",end ="")
        else:
            print (" ",end="")
    print()    
#9
n=5
for i in range(n,0,-1):
    print(" "*(n-i)+"* "*(i))
for j in range(2,n+1):
    print(" "*(n-j)+"* "*(j))
print()    
#10
n=4
for i in range  (1,n+1):
    print("*"*(i)+(" "*((n-i)*2))+"*"*i )
for j in range (4,0,-1):
    print(("*"*(j)+" "*((n-j)*2))+"*"*j)
print()            
#11
n=5
for  i in range (1,n+1):
    for j in range (1,i+1):
        print(j,end="")
    print()
#12
n=5
for i in range (1,n+1):
    for j in range (1,i+1):
        print (i,end="")
    print() 
#13   
n=5
for i  in range (n,0,-1):
    for j in range (1,i+1):
        print(j,end="")
    print()
#14
n=5
num=1
for i in range (1,n+1):
    for j in range (1,i+1):
        print(num,end="")
        num+=1
    print()
#15
n=5
for i in range (1,n+1):
    print(" "*(n-i),end="")
    for j in range (1,i+1):
        print(j,end="")
    for k in range (i-1,0,-1):
        print(k,end="")
    print()        
#q19
n=5
for i  in range (1,n+1):
    for j in range (1,i+1):
        print (chr(64+j),end="")
    print()
#q20
n=5
for i in range (0,n+1,1):
    for j in range(0,i):
        print(chr(64+i),end="")
    print()
#21
n=5
for i in range (n,0,-1):
    for j in range (1,i+1):
        print(chr(64+j),end="")
    print()    
#22
n=5
for i in range(1,n+1):
    print(" "*(n-i),end="")
    for j in range(1,i+1):
        print(chr(64+j),end="")
    for j in range (i-1,0,-1):
        print (chr(64+j),end="")
    print()



