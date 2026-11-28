try:
    a= int(input("enter a number:"))
    b= int(input("enter another number:"))
    print(a/b)

except ZeroDivisionError:
    print("cannot be divided by zero!")

except ValueError:
    print("please enter a valid number")  