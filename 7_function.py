def myclass():
    print("welcome to python class")
    
    
myclass()    

def myclass(course):
    print("welcome to ",course," class")
myclass("java")    


def add(a,b):
    print(a+b)
    
add(10,20)   

def sub(x,y):
    print(x-y) 
    
    
sub(10,20)  

def sleep(x):
    print(x)  
    
    
sleep("monday")    


def fun():
    return "welcome"
    print("java")

print(fun())


def mul(x,y):
    return x*y

print(mul(10,20))

print("*************************************")

def even(num):
    if(num%2==0):
        print("given number is even ",num)
        
even(10)        

def printdata(name):
    for i in range(1,20):
        print(i," ",name)
 
printdata("gv-infotech")      

add(100,200)  


def addition(*args):
    total=0
    
    for num in args:
        total += num
    
    return total   
print(addition(10,20,30,40))


def fun1(*args):
    print(args)
    
    
fun1("java","sql","python","c++",10,20,100)