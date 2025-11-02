import random

# Creating a list of 10 random integers
numbers = []

for i in range(10):
    numbers.append(random.randint(1, 50))

print(f"Random numbers: {numbers}")