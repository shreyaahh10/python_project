# Demonstrate use of comparison and logical operators (>, <, ==, !=, and, or, not). 
a = 10
b=57
## Comparison operators
print("a > b:", a > b)
print("a < b:", a < b)
print("a == b:", a == b)
print("a != b:", a != b)

## Logical operators
x = 5      # True if a is positive
y = 10      # True if b is positive
z=False
print(x>0 and y>0)   # True if both are True
print(x>5 or y>15)    # True if at least one is True
print(not z)     # Reverses True/False