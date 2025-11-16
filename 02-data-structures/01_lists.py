"""
資料結構 01: List (列表)
Python 最常用的資料結構
"""

print("=" * 60)
print("Python List（列表）")
print("=" * 60)
print()

# ==================== 1. 建立 List ====================

print("1️⃣ 建立 List")
print("-" * 60)

# 空列表
empty_list = []
empty_list2 = list()

# 有初始值的列表
numbers = [1, 2, 3, 4, 5]
fruits = ['apple', 'banana', 'orange']
mixed = [1, 'hello', 3.14, True]  # 可以混合不同型別

print(f"numbers = {numbers}")
print(f"fruits = {fruits}")
print(f"mixed = {mixed}")
print()

# ==================== 2. 存取元素 ====================

print("2️⃣ 存取元素（索引從 0 開始）")
print("-" * 60)

fruits = ['apple', 'banana', 'orange', 'grape']
print(f"fruits = {fruits}")
print()

print(f"第 1 個元素 fruits[0] = {fruits[0]}")
print(f"第 2 個元素 fruits[1] = {fruits[1]}")
print(f"最後一個元素 fruits[-1] = {fruits[-1]}")
print(f"倒數第 2 個 fruits[-2] = {fruits[-2]}")
print()

# ==================== 3. 切片（Slicing）====================

print("3️⃣ 切片（Slicing）")
print("-" * 60)

numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
print(f"numbers = {numbers}")
print()

print(f"前 3 個: numbers[:3] = {numbers[:3]}")
print(f"第 3 到 6 個: numbers[3:7] = {numbers[3:7]}")
print(f"最後 3 個: numbers[-3:] = {numbers[-3:]}")
print(f"每隔一個: numbers[::2] = {numbers[::2]}")
print(f"反轉: numbers[::-1] = {numbers[::-1]}")
print()

# ==================== 4. 修改 List ====================

print("4️⃣ 修改 List")
print("-" * 60)

fruits = ['apple', 'banana', 'orange']
print(f"原始: {fruits}")

# 修改單個元素
fruits[1] = 'grape'
print(f"修改後: {fruits}")

# 修改多個元素（切片賦值）
fruits[0:2] = ['kiwi', 'mango']
print(f"批量修改: {fruits}")
print()

# ==================== 5. 新增元素 ====================

print("5️⃣ 新增元素")
print("-" * 60)

numbers = [1, 2, 3]
print(f"原始: {numbers}")

# append() - 在尾部新增
numbers.append(4)
print(f"append(4): {numbers}")

# insert() - 在指定位置插入
numbers.insert(0, 0)  # 在索引 0 的位置插入
print(f"insert(0, 0): {numbers}")

# extend() - 擴展列表
numbers.extend([5, 6, 7])
print(f"extend([5, 6, 7]): {numbers}")
print()

# ==================== 6. 刪除元素 ====================

print("6️⃣ 刪除元素")
print("-" * 60)

fruits = ['apple', 'banana', 'orange', 'grape']
print(f"原始: {fruits}")

# remove() - 刪除指定值（第一個符合的）
fruits.remove('banana')
print(f"remove('banana'): {fruits}")

# pop() - 刪除並回傳指定索引的元素
popped = fruits.pop(1)
print(f"pop(1): {fruits}, 被刪除的: {popped}")

# pop() - 不給索引就刪除最後一個
last = fruits.pop()
print(f"pop(): {fruits}, 被刪除的: {last}")

# del - 刪除指定索引
numbers = [1, 2, 3, 4, 5]
del numbers[2]
print(f"del numbers[2]: {numbers}")

# clear() - 清空列表
numbers.clear()
print(f"clear(): {numbers}")
print()

# ==================== 7. List 方法 ====================

print("7️⃣ 常用 List 方法")
print("-" * 60)

numbers = [3, 1, 4, 1, 5, 9, 2, 6]
print(f"numbers = {numbers}")
print()

print(f"長度: len(numbers) = {len(numbers)}")
print(f"計數: numbers.count(1) = {numbers.count(1)}")  # 1 出現幾次
print(f"索引: numbers.index(4) = {numbers.index(4)}")  # 4 在哪個位置

# 排序
numbers.sort()
print(f"排序: numbers.sort() → {numbers}")

numbers.sort(reverse=True)
print(f"反向排序: {numbers}")

# 反轉
numbers.reverse()
print(f"反轉: numbers.reverse() → {numbers}")
print()

# ==================== 8. List 運算 ====================

print("8️⃣ List 運算")
print("-" * 60)

list1 = [1, 2, 3]
list2 = [4, 5, 6]

# 連接
combined = list1 + list2
print(f"{list1} + {list2} = {combined}")

# 重複
repeated = list1 * 3
print(f"{list1} * 3 = {repeated}")

# 成員檢查
print(f"2 in {list1} = {2 in list1}")
print(f"10 in {list1} = {10 in list1}")
print()

# ==================== 9. List 推導式 ====================

print("9️⃣ List 推導式（進階）")
print("-" * 60)

# 產生平方數
squares = [x**2 for x in range(1, 6)]
print(f"平方數: {squares}")

# 篩選偶數
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [x for x in numbers if x % 2 == 0]
print(f"偶數: {evens}")
print()

# ==================== 10. 實用範例 ====================

print("🔟 實用範例")
print("-" * 60)

# 範例 1: 購物清單
shopping_list = []
shopping_list.append("牛奶")
shopping_list.append("麵包")
shopping_list.append("雞蛋")

print("🛒 購物清單:")
for i, item in enumerate(shopping_list, 1):
    print(f"  {i}. {item}")
print()

# 範例 2: 成績處理
scores = [85, 92, 78, 95, 88]
average = sum(scores) / len(scores)
highest = max(scores)
lowest = min(scores)

print("📊 成績統計:")
print(f"  所有成績: {scores}")
print(f"  平均: {average:.1f}")
print(f"  最高: {highest}")
print(f"  最低: {lowest}")
print()

# ==================== 學習總結 ====================

print("=" * 60)
print("💡 學習重點總結")
print("=" * 60)
print("""
1. List 建立:
   list = [1, 2, 3]

2. 存取:
   list[0]    第一個
   list[-1]   最後一個
   list[1:3]  切片

3. 新增:
   append()  尾部新增
   insert()  指定位置插入
   extend()  擴展列表

4. 刪除:
   remove()  刪除指定值
   pop()     刪除並回傳
   del       刪除指定索引
   clear()   清空

5. 其他:
   sort()    排序
   reverse() 反轉
   count()   計數
   index()   查找索引

下一個: 02_dictionaries.py（字典）
""")

# ==================== 練習題 ====================

print("\n" + "=" * 60)
print("🎯 練習題")
print("=" * 60)
print("""
1. 建立一個列表存放 5 個你喜歡的食物

2. 從列表中刪除第 3 個食物

3. 在列表開頭插入一個新食物

4. 印出列表中的所有食物（使用 for 迴圈）

5. 建立一個新列表，包含原列表中所有字串長度 > 5 的食物

試著完成這些練習！
""")


