print("tuple")     # Tuple means ()

a=("apple","banana",123,-10,"mango","apple")

print(a)
print(type(a))
print(a.count('apple')) # it takes full word
print(a.index("banana"))

b=list(a)
print(b)
b.append("welcome")
print(b)
print(a)

print("apple" in a)


c=(10,100,6,8,2)
print(c)
print(max(c))
print(min(c))
print(sum(c))
print(sorted(c))
print(c[3])
print(c[-2])

for i in c:
    print(c*2)



d=["apple"]
print(d)
#list comprehenses (uppercase needs to be discussed )


e = (10,20,30,40,50) # 1st example
print(e)

fruits = ("Apple","Banana","Mango","Orange") # 2nd example
print(fruits[0])
print(fruits[3])
print(fruits[1])

numbers = (5,10,15,20,25,30)  # 3rd example
numbers_length = len(numbers)
print (numbers_length)

colors = ("Red","Green","Blue","Yellow")  # 4th example
if "Blue" in colors:
    print("Blue is present")
else:
    print("Blue is not present")

animals = ("Dog","cat","cow","rat") # 5th example
for animals in animals:
    print(animals)

numbers = (5,10,15,10,20,10,25) # 6th example
count = numbers.count(10)
print("10 appears", count, "times.")

cities = ("Delhi","Mumbai","Hyderabad","Chennai","Bangalore") # 7th example
index = cities.index("Hyderabad")
print("Index of Hyderabad:", index)

tuple1 = (1,2,3) # 8th example
tuple2 = (4,5,6)
result = tuple1 + tuple2
print(result)

numbers = (10, 20, 30, 40, 50, 60, 70)  # 9th example
print(numbers[:3])
print(numbers[-2:])
print(numbers[2:5])

marks = (85, 92, 78, 96, 88, 73)  # 10th example
print("Maximum Marks:", max(marks))
print("Minimum Marks:", min(marks))

data = (10, 20, 30, 40, 50)   # 11th example
data = list(data)
data.append(60)
data = tuple(data)
print("Updated Tuple:")
print(data)


