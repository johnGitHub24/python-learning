"""
Python 基礎 05: 迴圈
學習 for 和 while 迴圈
"""

print("=" * 60)
print("Python 迴圈")
print("=" * 60)
print()

# ==================== 1. for 迴圈基礎 ====================

print("1️⃣ for 迴圈 - range()")
print("-" * 60)

# range(5) 產生 0, 1, 2, 3, 4
print("range(5):")
for i in range(5):
    print(f"  i = {i}")
print()

# range(1, 6) 產生 1, 2, 3, 4, 5
print("range(1, 6):")
for i in range(1, 6):
    print(f"  i = {i}")
print()

# range(0, 10, 2) 產生 0, 2, 4, 6, 8（步進為 2）
print("range(0, 10, 2):")
for i in range(0, 10, 2):
    print(f"  i = {i}")
print()

# ==================== 2. 迭代列表 ====================

print("2️⃣ 迭代列表（List）")
print("-" * 60)

fruits = ['apple', 'banana', 'orange']
print(f"fruits = {fruits}")
print()

# 方法 1: 直接迭代元素
print("方法 1: 直接迭代元素")
for fruit in fruits:
    print(f"  我喜歡 {fruit}")
print()

# 方法 2: 使用索引
print("方法 2: 使用 enumerate() 取得索引")
for index, fruit in enumerate(fruits):
    print(f"  {index + 1}. {fruit}")
print()

# ==================== 3. 迭代字典 ====================

print("3️⃣ 迭代字典（Dictionary）")
print("-" * 60)

student = {
    'name': 'Alice',
    'age': 20,
    'major': 'Computer Science'
}

# 迭代鍵
print("迭代鍵 (keys):")
for key in student.keys():
    print(f"  {key}")
print()

# 迭代值
print("迭代值 (values):")
for value in student.values():
    print(f"  {value}")
print()

# 迭代鍵值對
print("迭代鍵值對 (items):")
for key, value in student.items():
    print(f"  {key}: {value}")
print()

# ==================== 4. while 迴圈 ====================

print("4️⃣ while 迴圈")
print("-" * 60)

count = 1
print("倒數 5 秒:")
while count <= 5:
    print(f"  {count}...")
    count += 1
print("  時間到！")
print()

# ==================== 5. break（跳出迴圈）====================

print("5️⃣ break - 跳出迴圈")
print("-" * 60)

print("尋找第一個偶數:")
for num in [1, 3, 5, 8, 9, 10]:
    if num % 2 == 0:
        print(f"  找到了！{num} 是偶數")
        break  # 找到後立即跳出
    print(f"  {num} 不是偶數")
print()

# ==================== 6. continue（跳過本次）====================

print("6️⃣ continue - 跳過本次迭代")
print("-" * 60)

print("只印出偶數:")
for num in range(1, 11):
    if num % 2 != 0:
        continue  # 奇數就跳過
    print(f"  {num}")
print()

# ==================== 7. 巢狀迴圈 ====================

print("7️⃣ 巢狀迴圈")
print("-" * 60)

print("九九乘法表（部分）:")
for i in range(2, 4):
    for j in range(1, 6):
        print(f"  {i} × {j} = {i * j}")
    print()  # 每段之間空一行

# ==================== 8. for-else ====================

print("8️⃣ for-else（特殊用法）")
print("-" * 60)

numbers = [1, 3, 5, 7, 9]
target = 6

print(f"在 {numbers} 中尋找 {target}:")
for num in numbers:
    if num == target:
        print(f"  找到了！")
        break
else:
    # 如果迴圈正常結束（沒有 break），執行 else
    print(f"  找不到 {target}")
print()

# ==================== 9. 實用範例 ====================

print("9️⃣ 實用範例")
print("-" * 60)

# 範例 1: 計算總和
print("範例 1: 計算 1 到 100 的總和")
total = 0
for i in range(1, 101):
    total += i
print(f"  1 + 2 + ... + 100 = {total}")
print()

# 範例 2: 篩選資料
print("範例 2: 篩選出及格的成績")
scores = [55, 78, 92, 45, 88, 67]
passed = []
for score in scores:
    if score >= 60:
        passed.append(score)
print(f"  所有成績: {scores}")
print(f"  及格成績: {passed}")
print()

# 範例 3: 倒數計時
print("範例 3: 簡單倒數")
for i in range(3, 0, -1):  # 從 3 倒數到 1
    print(f"  {i}...")
print("  GO! 🚀")
print()

# ==================== 10. 列表推導式預覽 ====================

print("🔟 列表推導式（進階預覽）")
print("-" * 60)

# 傳統寫法
squares = []
for i in range(1, 6):
    squares.append(i ** 2)
print(f"傳統寫法: {squares}")

# 列表推導式（一行完成）
squares = [i ** 2 for i in range(1, 6)]
print(f"推導式: {squares}")
print("（這是進階語法，第 5 章會詳細學習）")
print()

# ==================== 學習總結 ====================

print("=" * 60)
print("💡 學習重點總結")
print("=" * 60)
print("""
1. for 迴圈:
   for 變數 in 可迭代物件:
       程式碼

2. while 迴圈:
   while 條件:
       程式碼

3. 控制關鍵字:
   - break: 跳出迴圈
   - continue: 跳過本次，繼續下一次
   - else: 迴圈正常結束時執行

4. range() 函數:
   - range(n): 0 到 n-1
   - range(start, stop): start 到 stop-1
   - range(start, stop, step): 指定步進

5. enumerate():
   - 同時取得索引和值

重點: Python 用縮排表示程式碼區塊！

恭喜！你已完成基礎章節！
下一章: 02-data-structures（資料結構）
""")

# ==================== 練習題 ====================

print("\n" + "=" * 60)
print("🎯 練習題")
print("=" * 60)
print("""
1. 印出 1 到 20 的所有奇數

2. 計算階乘:
   5! = 5 × 4 × 3 × 2 × 1 = 120

3. FizzBuzz 遊戲:
   印出 1 到 30
   - 3 的倍數印 "Fizz"
   - 5 的倍數印 "Buzz"
   - 15 的倍數印 "FizzBuzz"
   - 其他印數字

4. 找出列表中的最大值（不用 max() 函數）:
   numbers = [23, 45, 12, 67, 34, 89, 11]

試著完成這些練習！
""")


