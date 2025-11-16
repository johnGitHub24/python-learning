# List comprehension：以表達式快速建立列表
squares = [n * n for n in range(10)]
print("Squares:", squares)

# 搭配條件過濾
evens = [n for n in range(20) if n % 2 == 0]
print("Evens:", evens)

# Dict comprehension
square_map = {n: n * n for n in range(5)}
print("Square map:", square_map)

# Set comprehension
unique_lengths = {len(word) for word in ["python", "data", "set", "map", "list"]}
print("Unique lengths:", unique_lengths)

# 巢狀 comprehension：攤平二維列表
matrix = [[1, 2], [3, 4], [5, 6]]
flattened = [x for row in matrix for x in row]
print("Flattened:", flattened)


