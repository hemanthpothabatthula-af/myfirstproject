# Typecasting = It is the process of converting a variable from one data type to another.
#               str(), int(), float(), bool().

name = "Hemanth"  #String
age = 24   #Integer
gpa = 9.7   #Float
is_student = False   #Boolean

name = bool(name)
print(name, (type(name)))   #changed string to boolean.

age = float(age)
print(age, (type(age)))   #changed Float to an Integer.

age = str(age)
print(age, (type(age)))   #changed Integer to a String.

gpa = int(gpa)
print(gpa, (type(gpa)))   #changed Float to an Integer.

gpa = str(gpa)
print(gpa, (type(gpa)))   #changed Float to a string.