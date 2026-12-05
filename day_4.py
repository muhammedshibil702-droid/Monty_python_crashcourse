weather = "sunny"

if weather == "sunny":
    print("Wear sunglasses")
elif weather == "rainy":
    print("Carry an umbrella")
elif weather == "cloudy":
    print("A perfect day for a walk")
elif weather == "windy":
    print("Be careful outside")
else:
    print("Unknown weather")


age = 20

if age < 0:
    print("Invalid age")
elif age < 5:
    print("Free entry")
elif age <= 12:
    print("Ticket price: ₹100")
elif age <= 59:
    print("Ticket price: ₹200")
else:
    print("Ticket price: ₹120")


unit = 150

if unit < 0:
    print("Invalid units")
elif unit <= 100:
    print("Low consumption")
elif unit <= 200:
    print("Medium consumption")
elif unit <= 300:
    print("High consumption")
else:
    print("Very high consumption")


score = 85

if score < 0 or score > 100:
    print("Invalid score")
elif score >= 90:
    print("Excellent performance")
elif score >= 75:
    print("Very good performance")
elif score >= 60:
    print("Good performance")
elif score >= 40:
    print("Needs improvement")
else:
    print("Failed")


role = "admin"

if role == "admin":
    print("Full access")
elif role == "teacher":
    print("Academic access")
elif role == "student":
    print("Learning access")
elif role == "guest":
    print("Limited access")
else:
    print("Invalid role")


favorite_languages = ["Python", "Java", "C++", "PHP", "JavaScript"]

if "Python" in favorite_languages:
    print("I like Python")

if "JavaScript" in favorite_languages:
    print("I like JavaScript")

if "Java" in favorite_languages:
    print("I like Java")

if "C++" in favorite_languages:
    print("I like C++")

if "PHP" in favorite_languages:
    print("I like PHP") 



    cart_items = ["laptop", "mobile", "mouse"]

if "laptop" in cart_items:
    print("Laptop found")

if "mobile" in cart_items:
    print("Mobile found")

if "headphones" in cart_items:
    print("Headphones found")

if "keyboard" in cart_items:
    print("Keyboard found")

if "mouse" in cart_items:
    print("Mouse found")




    marks = [80, 95, 100, 65, 30]

if any(mark < 35 for mark in marks):
    print("Failed in one or more subjects")

if any(mark > 90 for mark in marks):
    print("Excellent marks found")

if 100 in marks:
    print("Perfect score found")

if all(mark >= 35 for mark in marks):
    print("Passed all subjects")


destinations = ["Dubai", "Paris", "Tokyo", "London"]

if "Dubai" in destinations:
    print("Dubai is in my list")

if "London" in destinations:
    print("London is in my list")

if "Paris" in destinations:
    print("Paris is in my list")

if "Singapore" in destinations:
    print("Singapore is in my list")

if "Tokyo" in destinations:
    print("Tokyo is in my list")

pending_tasks = ["Study Python", "Complete assignment", "Practice coding"]

if len(pending_tasks) == 0:
    print("No pending tasks")
else:
    for task in pending_tasks:
        print(task)  



    numbers = [10, -5, 0, 20, -8, 15, 0, -3, 7, 0]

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

print("Positive numbers:", positive)
print("Negative numbers:", negative)
print("Zeros:", zero)    



numbers = list(range(1, 31))

even = 0
odd = 0

for num in numbers:
    if num % 2 == 0:
        print(num, "Even")
        even += 1
    else:
        print(num, "Odd")
        odd += 1

print("Total even numbers:", even)
print("Total odd numbers:", odd)



passwords = ["abc", "python1", "mypassword123", "hello", "coding123"]

for password in passwords:
    if len(password) < 6:
        print(password, "- Weak")
    elif len(password) <= 9:
        print(password, "- Medium")
    else:
        print(password, "- Strong")



        employees = ["Arun", "Rahul", "Anu", "John", "Amal"]

present_employees = ["Arun", "Anu", "Amal"]

for employee in employees:
    if employee in present_employees:
        print(employee, "- Present")
    else:
        print(employee, "- Absent")


        numbers = list(range(1, 51))

for num in numbers:
    if num % 4 == 0 and num % 6 == 0:
        print(num, "Divisible by both 4 and 6")
    elif num % 4 == 0:
        print(num, "Divisible by 4")
    elif num % 6 == 0:
        print(num, "Divisible by 6")
    else:
        print(num)