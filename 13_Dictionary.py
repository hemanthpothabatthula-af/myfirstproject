a={1:"java", 2:"sql", 3:"react"}
print(a,type(a))

print(a.keys())
print(a.items())
a.pop(2) # we need to insert the key
print(a)

a.popitem()
print(a)
b={1:"html"}
a.update(b)
print(a)

