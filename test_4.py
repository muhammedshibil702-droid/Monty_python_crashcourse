friend_list = ("suii",30.90,5)
print(friend_list[1])

#friend_list[2] = 36
print(friend_list)

friend_list = ("suii",30.90,36)
print(friend_list)


friend_list =("suii",30.90,56,34)
print(friend_list)




menu_items = (
    'rockfish sandwich', 'halibut nuggets', 'smoked salmon chowder',
    'salmon burger', 'crab cakes',
    )

print("You can choose from the following menu items:")
for item in menu_items:
    print(f"- {item}")

menu_items = (
    'rockfish sandwich', 'halibut nuggets', 'smoked salmon chowder',
    'black cod tips', 'king crab legs',
    )

print("\nOur menu has been updated.")
print("You can now choose from the following items:")
for item in menu_items:
    print(f"- {item}")

    alien_color = 'green'

if alien_color == 'green':
    print("You just earned 5 points!")





    alien_color = 'red'

if alien_color == 'green':
    print("You just earned 5 points!")


alien_color = 'green'

if alien_color == 'green':
    print("You just earned 5 points!")
else:
    print("You just earned 10 points!")


    alien_color = 'yellow'

if alien_color == 'green':
    print("You just earned 5 points!")
else:
    print("You just earned 10 points!")



alien_color = 'red'

if alien_color == 'green':
    print("You just earned 5 points!")
elif alien_color == 'yellow':
    print("You just earned 10 points!")
else:
    print("You just earned 15 points!")



    age = 17

if age < 2:
    print("You're a baby!")
elif age < 4:
    print("You're a toddler!")
elif age < 13:
    print("You're a kid!")
elif age < 20:
    print("You're a teenager!")
elif age < 65:
    print("You're an adult!")
else:
    print("You're an elder!")

    
favorite_fruits = ['blueberries', 'salmonberries', 'peaches']

if 'bananas' in favorite_fruits:
    print("You really like bananas!")
if 'apples' in favorite_fruits:
    print("You really like apples!")
if 'blueberries' in favorite_fruits:
    print("You really like blueberries!")
if 'kiwis' in favorite_fruits:
    print("You really like kiwis!")
if 'peaches' in favorite_fruits:
    print("You really like peaches!")

    requested_toppings = []

if requested_toppings:
    for topping in requested_toppings:
        print("Adding", topping)
else:
    print("Are you sure you want a plain pizza?")

available_toppings = ['mushrooms', 'corn', 'olives', 'paneer', 'tomato']
requested_toppings = ['olives', 'chicken', 'corn']

for topping in requested_toppings:
    if topping in available_toppings:
        print(f"Adding {topping}...")
    else:
        print(f"Sorry, {topping} is not available.")

requested_toppings = ['mushrooms', 'extra cheese', 'corn']

for  topping in requested_toppings:
    if topping == 'extra cheese':
        print("Adding EXTRA cheese 🧀🔥")
    else:
        print(f"Adding {topping}...")

banned_users = ['rohan', 'megha']
user = 'megha'

if user in banned_users:
    print("Access Denied ❌")
else:
    print("Welcome!")






