first = "Hello"
second = "World"

result = first + " " + second
print(result)


text = "Prem"
print("First character:", text[0])
print("Last character:", text[-1])


text = "I am learning Python"
if "Python" in text:
    print("Word found")
else:
    print("Word not found")
     

text = "I love Java"
new_text = text.replace("Java", "Python")
print(new_text)


text = "I am learning Python"
count = text.count(" ")
print("Total spaces:", count)


text = "i am learning python"
result = text.title()
print(result)


text = "   Hello Python   "
result = text.strip()
print("Original:", text)
print("After removing spaces:", result)


text = "Python is easy to learn"
if text.startswith("Python"):
    print("The string starts with Python")
else:
    print("The string does not start with Python")


text = "Hello Python"
position = text.find("P")
print("Character position:", position)


text = "Python"
reverse = ""

for ch in text:
    reverse = ch + reverse
print("Original string:", text)
print("Reversed string:", reverse)


text = "programming"
count = text.count("m")
print("Character m appears:", count, "times")


text = "12345"
if text.isdigit():
    print("String contains only digits")
else:
    print("String contains other characters")


text = "HELLO PYTHON"
if text.isupper():
    print("String is in uppercase")
else:
    print("String is not in uppercase")


text = "python programming"
result = text.capitalize()
print("Original string:", text)
print("Updated string:", result)


text = "Hello Python"
result = text.replace("o", "")
print("Original string:", text)
print("Updated string:", result)


text = "I love learning Python"
words = text.split()
print(words)


text = "I am learning Python"
if text.endswith("Python"):
    print("String ends with Python")
else:
    print("String does not end with Python")


text = "I am learning Python programming"
words = text.split()
print("Total number of words:", len(words))


text = "Hello Python"
result = text.swapcase()
print("Original string:", text)
print("Updated string:", result)


text = "Python"
result = text[1:]
print("Original string:", text)
print("Updated string:", result)


text = "Programming"
result = text[:-1]
print("Original string:", text)
print("Updated string:", result)


text = "banana"
letter = "a"
frequency = text.count(letter)
print("Letter:", letter)
print("Frequency:", frequency)


text = "Python"
for ch in text:
    print(ch)


# sentence = input("Enter a sentence: ")
# words = sentence.split()
# print("Total words:", len(words))


numbers = [12, 45, 23, 67, 34, 89, 10]
largest = numbers[0]
for num in numbers:
    if num > largest:
        largest = num       
print("Largest number:", largest)


numbers = [12, 7, 23, 44, 56, 9, 32, 18]
even = 0
odd = 0
for num in numbers:
   if num%2 == 0:
    even += 1
   else:
    odd += 1
print("Even numbers:", even)
print("Odd numbers:", odd)


# num = int(input("Enter a number: "))
# if num > 0:
#     print("Positive number")
# elif num < 0:
#     print("Negative number")
# else:
#     print("The number is zero")


total = 0
for i in range(1, 11):
    total += i
print("Sum:", total)


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# if a > b:
#     print("Largest number:", a)
# elif b > a:
#     print("Largest number:", b)
# else:
#     print("Both numbers are equal")


# num = int(input("Enter a number: "))
# for i in range(1, 11):
#     print(num, "x", i, "=", num * i)


# num = int(input("Enter a number: "))
# total = 0
# while num > 0:
#     digit = num % 10
#     total += digit
#     num //= 10
# print("Sum of digits:", total)


# num = int(input("Enter a number: "))
# reverse = 0
# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num //= 10
# print("Reversed number:", reverse)


# num = int(input("Enter a number: "))
# count = 0
# while num > 0:
#     count += 1
#     num //= 10
# print("Total digits:", count)


# year = int(input("Enter a year: "))
# if year % 400 == 0:
#     print("Leap year")
# elif year % 100 == 0:
#     print("Not a leap year")
# elif year % 4 == 0:
#     print("Leap year")
# else:
#     print("Not a leap year")


# a = float(input("Enter first number: "))
# b = float(input("Enter second number: "))
# c = float(input("Enter third number: "))
# average = (a + b + c) / 3
# print("Average:", average)


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# print("Before swapping:", a, b)
# a, b = b, a
# print("After swapping:", a, b)


# numbers = [45, 12, 67, 8, 34, 21]
# smallest = numbers[0]
# for num in numbers:
#     if num < smallest:
#         smallest = num
# print("Smallest number:", smallest)


# radius = float(input("Enter the radius: "))
# pi = 3.14
# area = pi * radius * radius
# print("Area of circle:", area)


# num = int(input("Enter a number: "))
# if num % 10 == 0:
#     print("Multiple of 10")
# else:
#     print("Not a multiple of 10")


# celsius = float(input("Enter temperature in Celsius: "))
# fahrenheit = (celsius * 9/5) + 32
# print("Temperature in Fahrenheit:", fahrenheit)


# num = int(input("Enter a number: "))
# square = num * num
# print("Square:", square)


# num = int(input("Enter a number: "))
# if num % 2 == 0:
#     print("Divisible by 2")
# else:
#     print("Not divisible by 2")


# num = int(input("Enter a number: "))
# if num > 100:
#     print("Greater than 100")
# else:
#     print("100 or less")


# km = float(input("Enter distance in kilometers: "))
# meters = km * 1000
# print("Distance in meters:", meters)


# length = float(input("Enter length: "))
# width = float(input("Enter width: "))
# perimeter = 2 * (length + width)
# print("Perimeter:", perimeter)


num = int(input("Enter a number: "))
last_digit = num % 10
print("Last digit:", last_digit)