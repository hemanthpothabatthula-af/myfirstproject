a=10
b=20
print(a+b)   #30
print(a-b)    #-10
print(a*b)   #200
print(a/b)  #0.5
print(a%b) #10


print("******************************************")
#relational
print(a<b)   #t
print(a>b)   #f
print(a<=b)   #t
print(a>=b)  #f
print(a==b)  #f
print(a!=b)  #t
print("******************************************")
#assignment
d=10
print(d)
d+=10
print(d)
print("******************************************")
#logical and or
i=10
j=20
print(i<j and i>j) #f
print(i!=j and i<j) #t
print(i<j or i>j) #t
print(i>j or i==j) #f
print("******************************************")
#bitwise
x=5
y=10
print(x&y) #0
print(x|y) #15
print("******************************************")
#membership in not-in
course="python"
print("t,o,p" in course)  #true
subject="java"
print(subject not in course)

print("******************************************")
#identity op
q=10
o=20
print(q is o)  #f
print(q is not o)
