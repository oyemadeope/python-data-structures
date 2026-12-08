# Question 1: Multiply all items in a list

numbers = [2, 3, 6]
product = 1

for number in numbers:
    product *= number

print("Q1 Result:", product)


# Question 2: Sort tuples by their last element

tuples = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]

tuples.sort(key=lambda item: item[-1])

print("Q2 Result:", tuples)


# Question 3: Combine dictionaries and add common values

d1 = {"a": 100, "b": 200, "c": 300}
d2 = {"a": 300, "b": 200, "d": 400}

combined = d2.copy()

for key, value in d1.items():
    if key in combined:
        combined[key] += value
    else:
        combined[key] = value

print("Q3 Result:", combined)


# Question 4: Create a dictionary containing i and i squared

n = int(input("Enter a number for Q4: "))

squares = {}

for i in range(1, n + 1):
    squares[i] = i * i

print("Q4 Result:", squares)


# Question 5: Sort tuples by their float value

items = [
    ("item1", "12.20"),
    ("item2", "15.10"),
    ("item3", "24.5")
]

items.sort(key=lambda item: float(item[1]), reverse=True)

print("Q5 Result:", items)


# Question 6: Create, iterate, add to, and remove from a set

numbers_set = {0, 1, 2, 3, 4}

print("Q6 Original set:", numbers_set)

print("Q6 Set items:")
for number in numbers_set:
    print(number)

numbers_set.add(5)
numbers_set.add(6)

numbers_set.remove(0)

print("Q6 Updated set:", numbers_set)