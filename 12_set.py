a={"welcome"}      # Set means {}

print(a)
print(type(a))
b={10,100,1,5,1,100}   #unordered and unique
print(b)
b.add(300)
print(b)
b.pop()  #remove  first value
print(b)
b.pop()
print(b)

c={1,10,100,5}

d={1,100,20}
print(c.intersection(d))
print(c.union(d))
print(c,d)
print(d.difference(c))
print(c.difference_update(d))
print(b)
e={1,100}
print(e)
e.discard(50)
print(e)
e.update(b)  #join
print(e)

l={10,100}
m={1,2,10,100}
#print(l.isdisjoint(m))
print(l.issubset(m))
print(m.issuperset(l))




#Examples

numbers = {10,20,30,40,50}  # 1st example
print(numbers)

numbers = {1,2,3,4}  # 2nd example
numbers.add(5)
print(numbers)

numbers = {10,20,30,40}  # 3rd example
numbers.remove(20)
print(numbers)

numbers = {5,10,15,20}  # 4th example
if 15 in numbers:
    print("15 is present")
else:
    print("15 is not present")

fruits = {"Apple","Banana","Mango","Orange","Grapes"}  # 5th example
print(len(fruits))

numbers = {10,20,10,30,20,40,50,40}  # 6th example
unique_numbers = set(numbers)
print(unique_numbers)

colors = {"Red","Blue","Green","Yellow","Black"}  # 7th example
for color in colors:
    print(color)

x={1,2,3}   # 8th example
y={3,4,5}
union = x.union(y)
print(union)

f={10,20,30,40}   # 9th example
j={30,40,50,60}
commonelements = f.intersection(j)
print(commonelements)

n={1,2,3,4,5}   # 10th example
o={4,5,6,7}
elements = n.difference(o)
print(elements)

numbers = set()    # 11th example
for i in range(10):
    number = int(input("Enter a number: "))
    numbers.add(number)
print("Unique numbers:", numbers)
print("Total unique elements:", len(numbers))