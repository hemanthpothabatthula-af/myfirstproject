a=["java",123,True,3.15]    # List means []

print(a)
a.append("python")
print(a)
print(a.index(123))
print(a.pop())
a.insert(0,"sql")  #list is mutable   change the order

print(a)
a.remove("java")
print(a)
#a.clear()
print(a.index("sql"))
print(a)
print(a.copy())

print("***********************************8")
b=[100,10,2,4,1]
print(b)
b.sort()
print(b)


print(100 in b)
for i in b:
    print(b[2])

print(b[1:5])
print(a+b)

#Examples

# 1. Create a list containing five integer numbers.
numbers = [10, 20, 30, 40, 50]
print(numbers)


# 2. Create a list of five fruits and print it.
fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]
print(fruits)


# 3. Create a mixed list containing an integer, float, string, and boolean.
mixed = [10, 3.14, "Python", True]
print(mixed)


# 4. Create an empty list and print it.
my_list = []
print(my_list)


# 5. Create a list using user input (take five numbers).
numbers = []
for i in range(5):
    num = int(input("Enter a number: "))
    numbers.append(num)
print(numbers)


# 6. Print the length of a list.
numbers = [10, 20, 30, 40, 50]
print(len(numbers))


# 7. Print the data type of a list.
numbers = [10, 20, 30, 40, 50]
print(type(numbers))


# 8. Create a list using the list() constructor.
numbers = list((10, 20, 30, 40, 50))
print(numbers)


# 9. Store the names of five students in a list.
students = ["Alice", "Bob", "Charlie", "David", "Emma"]
print(students)


# 10. Print all elements of a list using the print() function.
numbers = [10, 20, 30, 40, 50]
print(numbers)


# 11. Print the first element of a list.
numbers = [12, 45, 7, 34, 89]
print(numbers[0])


# 12. Print the last element of a list.
numbers = [12, 45, 7, 34, 89]
print(numbers[-1])


# 13. Print the third element of a list.
numbers = [12, 45, 7, 34, 89]
print(numbers[2])


# 14. Print the second last element.
numbers = [12, 45, 7, 34, 89]
print(numbers[-2])


# 15. Access an element using a negative index.
numbers = [12, 45, 7, 34, 89]
print(numbers[-3])


# 16. Print elements from index 1 to index 3.
numbers = [12, 45, 7, 34, 89]
print(numbers[1:4])


# 17. Print the first three elements using slicing.
numbers = [12, 45, 7, 34, 89]
print(numbers[:3])


# 18. Print the last three elements.
numbers = [12, 45, 7, 34, 89]
print(numbers[-3:])


# 19. Reverse the list using slicing.
numbers = [12, 45, 7, 34, 89]
print(numbers[::-1])


# 20. Print every alternate element.
numbers = [12, 45, 7, 34, 89, 21]
print(numbers[::2])


# 21. Replace the first element with another value.
numbers = [10, 20, 30, 40, 50]
numbers[0] = 100
print(numbers)


# 22. Change the last element of the list.
numbers = [10, 20, 30, 40, 50]
numbers[-1] = 500
print(numbers)


# 23. Replace the third element with a new value.
numbers = [10, 20, 30, 40, 50]
numbers[2] = 300
print(numbers)


# 24. Replace multiple elements using slicing.
numbers = [10, 20, 30, 40, 50]
numbers[1:4] = [200, 300, 400]
print(numbers)


# 25. Append a new element to the list.
numbers = [10, 20, 30, 40, 50]
numbers.append(60)
print(numbers)


# 26. Insert an element at index 2.
numbers = [10, 20, 30, 40, 50]
numbers.insert(2, 100)
print(numbers)


# 27. Extend a list using another list.
list1 = [10, 20, 30]
list2 = [40, 50, 60]
list1.extend(list2)
print(list1)


# 28. Concatenate two lists.
list1 = [10, 20, 30]
list2 = [40, 50, 60]
result = list1 + list2
print(result)


# 29. Repeat a list three times.
numbers = [10, 20, 30]
result = numbers * 3
print(result)


# 30. Update all even numbers in a list by multiplying them by 2.
numbers = [1, 2, 3, 4, 5, 6]
for i in range(len(numbers)):
    if numbers[i] % 2 == 0:
        numbers[i] = numbers[i] * 2
print(numbers)


# 31. Remove the last element using pop().
numbers = [10, 20, 30, 40, 50]
numbers.pop()
print(numbers)


# 32. Remove an element by value using remove().
numbers = [10, 20, 30, 40, 50]
numbers.remove(30)
print(numbers)


# 33. Delete an element using del.
numbers = [10, 20, 30, 40, 50]
del numbers[2]
print(numbers)


# 34. Clear all elements from a list.
numbers = [10, 20, 30, 40, 50]
numbers.clear()
print(numbers)


# 35. Remove the first occurrence of a number.
numbers = [10, 20, 30, 20, 40]
numbers.remove(20)
print(numbers)


# 36. Remove all occurrences of a given number.
numbers = [10, 20, 30, 20, 40, 20, 50]
numbers = [x for x in numbers if x != 20]
print(numbers)


# 37. Delete elements from index 2 to index 5.
numbers = [10, 20, 30, 40, 50, 60, 70]
del numbers[2:6]
print(numbers)


# 38. Remove the first and last elements.
numbers = [10, 20, 30, 40, 50]
numbers.pop(0)
numbers.pop()
print(numbers)


# 39. Pop an element from a specific index.
numbers = [10, 20, 30, 40, 50]
numbers.pop(2)
print(numbers)


# 40. Delete every alternate element.
numbers = [10, 20, 30, 40, 50, 60]
del numbers[::2]
print(numbers)


# 41. Check whether a number exists in a list.
numbers = [10, 20, 30, 40, 50]
if 30 in numbers:
    print("Number exists")
else:
    print("Number does not exist")


# 42. Count how many times an element appears.
numbers = [10, 20, 20, 30, 20, 40]
print(numbers.count(20))


# 43. Find the index of an element.
numbers = [10, 20, 30, 40, 50]
print(numbers.index(30))


# 44. Find the maximum element.
numbers = [12, 45, 7, 34, 89]
print(max(numbers))


# 45. Find the minimum element.
numbers = [12, 45, 7, 34, 89]
print(min(numbers))


# 46. Find the sum of all elements.
numbers = [12, 45, 7, 34, 89]
print(sum(numbers))


# 47. Find the average of the elements.
numbers = [10, 20, 30, 40, 50]
average = sum(numbers) / len(numbers)
print(average)


# 48. Find the largest and smallest elements without using max() and min().
numbers = [12, 45, 7, 34, 89]
largest = numbers[0]
smallest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num
print("Largest:", largest)
print("Smallest:", smallest)


# 49. Check whether a list is empty.
numbers = []
if len(numbers) == 0:
    print("List is empty")
else:
    print("List is not empty")


# 50. Print all even numbers present in a list.
numbers = [12, 45, 7, 34, 89, 21, 18, 56]
for num in numbers:
    if num % 2 == 0:
        print(num)


# 51. Find the sum of all odd numbers in a list.
numbers = [12, 45, 7, 34, 89, 21]
total = 0
for num in numbers:
    if num % 2 != 0:
        total = total + num
print(total)


# 52. Count even and odd numbers separately.
numbers = [12, 45, 7, 34, 89, 21, 18, 56]
even_count = 0
odd_count = 0
for num in numbers:
    if num % 2 == 0:
        even_count += 1
    else:
        odd_count += 1
print("Even numbers:", even_count)
print("Odd numbers:", odd_count)


# 53. Find the largest element.
numbers = [12, 45, 7, 34, 89, 21]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num
print("Largest:", largest)


# 54. Find the second largest element.
numbers = [12, 45, 7, 34, 89, 21]
unique_numbers = list(set(numbers))
unique_numbers.sort()
print("Second largest:", unique_numbers[-2])


# 55. Find the smallest element.
numbers = [12, 45, 7, 34, 89, 21]
smallest = numbers[0]
for num in numbers:
    if num < smallest:
        smallest = num
print("Smallest:", smallest)


# 56. Remove duplicate elements from a list.
numbers = [10, 20, 30, 20, 40, 10, 50]
new_list = []
for num in numbers:
    if num not in new_list:
        new_list.append(num)
print(new_list)


# 57. Reverse a list without using reverse().
numbers = [10, 20, 30, 40, 50]
reversed_list = []
for num in numbers:
    reversed_list.insert(0, num)
print(reversed_list)


# 58. Sort the list in ascending order.
numbers = [50, 20, 40, 10, 30]
numbers.sort()
print(numbers)


# 59. Sort the list in descending order.
numbers = [50, 20, 40, 10, 30]
numbers.sort(reverse=True)
print(numbers)


# 60. Merge two lists and remove duplicate elements.
list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]
result = list1 + list2
new_list = []
for num in result:
    if num not in new_list:
        new_list.append(num)
print(new_list)


# 61. Find common elements between two lists.
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
common = []
for num in list1:
    if num in list2:
        common.append(num)
print(common)


# 62. Find elements present in the first list but not in the second.
list1 = [10, 20, 30, 40, 50]
list2 = [30, 40, 50, 60, 70]
result = []
for num in list1:
    if num not in list2:
        result.append(num)
print(result)


# 63. Rotate a list to the left by one position.
numbers = [10, 20, 30, 40, 50]
numbers = numbers[1:] + numbers[:1]
print(numbers)


# 64. Rotate a list to the right by one position.
numbers = [10, 20, 30, 40, 50]
numbers = numbers[-1:] + numbers[:-1]
print(numbers)


# 65. Count positive, negative, and zero values.
numbers = [10, -5, 0, 20, -10, 0, 30]
positive = 0
negative = 0
zero = 0
for num in numbers:
    if num > 0:
        positive += 1
    elif num < 0:
        negative += 1
    else:
        zero += 1
print("Positive:", positive)
print("Negative:", negative)
print("Zero:", zero)


# 66. Find all prime numbers in a list.
numbers = [2, 3, 4, 5, 6, 7, 8, 11, 12, 13]
prime_numbers = []
for num in numbers:
    if num > 1:
        is_prime = True

        for i in range(2, num):
            if num % i == 0:
                is_prime = False
                break

        if is_prime:
            prime_numbers.append(num)
print(prime_numbers)


# 67. Create a new list containing squares of all elements.
numbers = [1, 2, 3, 4, 5]
squares = []
for num in numbers:
    squares.append(num ** 2)
print(squares)


# 68. Create a new list containing cubes of all elements.
numbers = [1, 2, 3, 4, 5]
cubes = []
for num in numbers:
    cubes.append(num ** 3)
print(cubes)


# 69. Separate even and odd numbers into two different lists.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = []
odd_numbers = []
for num in numbers:
    if num % 2 == 0:
        even_numbers.append(num)
    else:
        odd_numbers.append(num)
print("Even numbers:", even_numbers)
print("Odd numbers:", odd_numbers)


# 70. Find the frequency of each element in a list.
numbers = [10, 20, 10, 30, 20, 10, 40]
frequency = {}
for num in numbers:
    if num in frequency:
        frequency[num] += 1
    else:
        frequency[num] = 1
print(frequency)