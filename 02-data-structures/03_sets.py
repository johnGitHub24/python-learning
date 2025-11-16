# Set 是不重複、無序的集合
tags = {"python", "basics", "data", "python"}
print("Tags (unique):", tags)

# 新增/移除
tags.add("sets")
tags.discard("basics")
print("Updated tags:", tags)

# 集合運算
a = {1, 2, 3, 4}
b = {3, 4, 5}
print("Union:", a | b)
print("Intersection:", a & b)
print("Difference (a-b):", a - b)
print("Symmetric difference:", a ^ b)


