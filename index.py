# Normal way
numbers = [1, 2, 3, 4, 5]
squares = []
for n in numbers:
    squares.append(n*n)

print(squares)

# Using list comprehension
squares = [n*n for n in numbers]
print(squares)
