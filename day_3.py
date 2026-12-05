numbers=[1,2,3,4,5]
for number in numbers:
    print(number)
    sqr=number*number
    print("square the(number)={sqr}")



ceos=["sundar pichai","leo","faiz"]
for ceo in ceos:
    print(ceos)
    print("characters in the{ceo},length of the name{len(ceo)}" )

number=list(range(1,100))
for number in range (1,100):
    sqr_n=number**2
    cube_n=number**3
    print(sqr_n)
    print(cube_n) 
favorite_pizzas = ['pepperoni', 'hawaiian', 'veggie']

# Print the names of all the pizzas.
for pizza in favorite_pizzas:
    print(pizza)

print("\n")

# Print a sentence about each pizza.
for pizza in favorite_pizzas:
    print(f"I really love {pizza} pizza!")

print("\nI really love pizza!")

squares = []
for value in range(1, 11):
    squares.append(value ** 2)

numbers = list(range(1, 21))

for number in numbers:
    print(number)

    numbers = list(range(1, 1_000_001))

print(min(numbers))
print(max(numbers))
print(sum(numbers))


threes = list(range(3, 31, 3))

for number in threes:
    print(number)

    cubes = []
for number in range(1, 11):
    cube = number**3
    cubes.append(cube)

for cube in cubes:
    print(cube)

    cubes = [number**3 for number in range(1,11)]

for cube in cubes:
    print(cube)

