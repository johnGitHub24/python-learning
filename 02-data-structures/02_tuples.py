# Tuples 是不可變序列（immutable）
coordinates = (25.0330, 121.5654)
print("Coordinates:", coordinates)

# 打包/解包（packing/unpacking）
user = ("alice", 30, "Taipei")
name, age, city = user
print(f"Name={name}, Age={age}, City={city}")

# 巢狀 tuple
matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9),
)
print("Center element:", matrix[1][1])


