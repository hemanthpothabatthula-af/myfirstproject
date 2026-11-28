# Variable = A container for a value (String,Integer,Float,Boolean)
#           A variable behaves as if it was the value it contains.


#Strings
first_name = "Hemanth"
print(first_name)

print(f"Hello {first_name}")  # F string

food= "biryani"
print(f"I love {food}")

email = "qwerty@123.com"
print(f"Your email id is : {email}")

#Integer

age=24
print(age)
print(f"I am {age} years old")

quatity=100
print(f"I am buying {quatity} items")

num_of_people = 200
print(num_of_people)
print(f"There are {num_of_people} people attending the seminar")

#Float

price = 10.99
print(price, type(price))
print(f"The cost is ${price}")

gpa=9.7
print(gpa)
print(f"My GPA is {gpa}")

distance=123.66
print(distance)
print(f"The distance to Hyd is {distance} KM")

#Boolean

is_student = True
if is_student:
    print("You are a student")
else:
    print("You are not a student")

for_sale = False
if for_sale:
    print("This item is for sale")
else:
    print("This item is not for sale")

is_online = False
if is_online:
    print("You are online")
else:
    print("You are offline")
