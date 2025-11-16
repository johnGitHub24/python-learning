numbers = [5, 2, 9, 1, 5, 6]

# 以內建排序（由小到大）
print("Sorted:", sorted(numbers))

# 使用 key=lambda 客製排序邏輯：依尾數排序
print("Sort by last digit:", sorted(numbers, key=lambda n: n % 10))

# 搭配 filter/map + lambda：先過濾偶數，再平方
squared_evens = list(map(lambda n: n * n, filter(lambda n: n % 2 == 0, numbers)))
print("Squared evens:", squared_evens)


