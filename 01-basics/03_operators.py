left_operand = 10
right_operand = 3

print("Arithmetic Operators")
print(f"{left_operand} + {right_operand} = {left_operand + right_operand}")
print(f"{left_operand} - {right_operand} = {left_operand - right_operand}")
print(f"{left_operand} * {right_operand} = {left_operand * right_operand}")
print(f"{left_operand} / {right_operand} = {left_operand / right_operand}")
print(f"{left_operand} // {right_operand} = {left_operand // right_operand}")
print(f"{left_operand} % {right_operand} = {left_operand % right_operand}")
print(f"{left_operand} ** {right_operand} = {left_operand ** right_operand}")

print("\nComparison Operators")
print(f"{left_operand} == {right_operand} -> {left_operand == right_operand}")
print(f"{left_operand} != {right_operand} -> {left_operand != right_operand}")
print(f"{left_operand} > {right_operand} -> {left_operand > right_operand}")
print(f"{left_operand} < {right_operand} -> {left_operand < right_operand}")
print(f"{left_operand} >= {right_operand} -> {left_operand >= right_operand}")
print(f"{left_operand} <= {right_operand} -> {left_operand <= right_operand}")

print("\nLogical Operators")
is_even = (left_operand % 2 == 0)
is_gt_two = (right_operand > 2)
print(f"is_even and is_gt_two -> {is_even and is_gt_two}")
print(f"is_even or is_gt_two -> {is_even or is_gt_two}")
print(f"not is_even -> {not is_even}")

"""
Python 基礎 03: 運算子
學習各種運算子的使用
"""

print("=" * 60)
print("Python 運算子")
print("=" * 60)
print()

# ==================== 1. 算術運算子 ====================

print("1️⃣ 算術運算子")
print("-" * 60)

a = 10
b = 3

print(f"a = {a}, b = {b}")
print()
print(f"加法: a + b = {a + b}")
print(f"減法: a - b = {a - b}")
print(f"乘法: a * b = {a * b}")
print(f"除法: a / b = {a / b}")          # 結果是浮點數
print(f"整數除法: a // b = {a // b}")    # 只取整數部分
print(f"餘數: a % b = {a % b}")          # 取餘數
print(f"次方: a ** b = {a ** b}")        # 10 的 3 次方
print()

# ==================== 2. 比較運算子 ====================

print("2️⃣ 比較運算子（回傳 True/False）")
print("-" * 60)

x = 5
y = 10

print(f"x = {x}, y = {y}")
print()
print(f"等於: x == y = {x == y}")
print(f"不等於: x != y = {x != y}")
print(f"大於: x > y = {x > y}")
print(f"小於: x < y = {x < y}")
print(f"大於等於: x >= y = {x >= y}")
print(f"小於等於: x <= y = {x <= y}")
print()

# ==================== 3. 邏輯運算子 ====================

print("3️⃣ 邏輯運算子")
print("-" * 60)

is_adult = True
has_ticket = False

print(f"is_adult = {is_adult}, has_ticket = {has_ticket}")
print()
print(f"and（且）: is_adult and has_ticket = {is_adult and has_ticket}")
print(f"or（或）: is_adult or has_ticket = {is_adult or has_ticket}")
print(f"not（非）: not is_adult = {not is_adult}")
print()

# 實際應用範例
age = 20
has_id = True
can_enter = age >= 18 and has_id
print(f"年齡 {age} 且有證件 → 可以進入: {can_enter}")
print()

# ==================== 4. 賦值運算子 ====================

print("4️⃣ 賦值運算子（複合運算）")
print("-" * 60)

count = 10
print(f"初始值: count = {count}")

count += 5   # count = count + 5
print(f"count += 5 → {count}")

count -= 3   # count = count - 3
print(f"count -= 3 → {count}")

count *= 2   # count = count * 2
print(f"count *= 2 → {count}")

count //= 4  # count = count // 4
print(f"count //= 4 → {count}")
print()

# ==================== 5. 字串運算子 ====================

print("5️⃣ 字串運算子")
print("-" * 60)

str1 = "Hello"
str2 = "World"

# 字串連接
result = str1 + " " + str2
print(f"連接: '{str1}' + ' ' + '{str2}' = '{result}'")

# 字串重複
repeated = "Python! " * 3
print(f"重複: 'Python! ' * 3 = '{repeated}'")

# 成員運算
print(f"'Hell' in 'Hello' = {'Hell' in 'Hello'}")
print(f"'xyz' in 'Hello' = {'xyz' in 'Hello'}")
print()

# ==================== 6. 成員運算子 ====================

print("6️⃣ 成員運算子（in / not in）")
print("-" * 60)

fruits = ['apple', 'banana', 'orange']
print(f"fruits = {fruits}")
print()
print(f"'apple' in fruits = {'apple' in fruits}")
print(f"'grape' in fruits = {'grape' in fruits}")
print(f"'grape' not in fruits = {'grape' not in fruits}")
print()

# ==================== 7. 身份運算子 ====================

print("7️⃣ 身份運算子（is / is not）")
print("-" * 60)

a = [1, 2, 3]
b = [1, 2, 3]
c = a

print(f"a = {a}")
print(f"b = {b}")
print(f"c = a")
print()
print(f"a == b (值相同): {a == b}")
print(f"a is b (是同一個物件): {a is b}")
print(f"a is c (是同一個物件): {a is c}")
print()

# None 的比較（應該用 is）
value = None
print(f"value is None: {value is None}")  # ✅ 推薦
print(f"value == None: {value == None}")  # ⚠️ 可用但不推薦
print()

# ==================== 8. 運算子優先級 ====================

print("8️⃣ 運算子優先級")
print("-" * 60)

result1 = 2 + 3 * 4       # 乘法先執行
result2 = (2 + 3) * 4     # 括號最優先

print(f"2 + 3 * 4 = {result1}")
print(f"(2 + 3) * 4 = {result2}")
print()

print("優先級（高 → 低）:")
print("1. ()          括號")
print("2. **          次方")
print("3. *, /, //, % 乘除")
print("4. +, -        加減")
print("5. ==, !=, <, > 比較")
print("6. not         邏輯非")
print("7. and         邏輯且")
print("8. or          邏輯或")
print()

# ==================== 9. 實用範例 ====================

print("9️⃣ 實用範例")
print("-" * 60)

# 計算BMI
height = 1.75  # 公尺
weight = 70    # 公斤
bmi = weight / (height ** 2)
print(f"身高: {height}m, 體重: {weight}kg")
print(f"BMI: {bmi:.2f}")  # .2f 表示顯示 2 位小數
print()

# 判斷奇偶數
number = 17
is_even = (number % 2 == 0)
print(f"{number} 是偶數嗎? {is_even}")
print()

# 溫度轉換
celsius = 25
fahrenheit = celsius * 9/5 + 32
print(f"{celsius}°C = {fahrenheit}°F")
print()

# ==================== 學習總結 ====================

print("=" * 60)
print("💡 學習重點總結")
print("=" * 60)
print("""
1. 算術運算子: +, -, *, /, //, %, **
   - / 結果是浮點數
   - // 只取整數部分
   - ** 是次方運算

2. 比較運算子: ==, !=, >, <, >=, <=
   - 回傳 True 或 False

3. 邏輯運算子: and, or, not
   - 用於組合條件判斷

4. 其他運算子:
   - in / not in - 成員檢查
   - is / is not - 身份檢查
   - += -= *= /= - 複合賦值

5. 優先級:
   - 括號最優先
   - 不確定時加括號

下一個範例: 04_control_flow.py（控制流程）
""")

# ==================== 練習題 ====================

print("\n" + "=" * 60)
print("🎯 練習題")
print("=" * 60)
print("""
1. 計算圓的面積:
   半徑 = 5, π = 3.14159
   面積 = π × r²

2. 判斷閏年:
   年份能被 4 整除但不能被 100 整除
   或
   年份能被 400 整除
   
   提示: 使用 % 運算子

3. 計算折扣價:
   原價 = 1000
   折扣 = 20%（0.2）
   計算折扣後的價格

試著寫出你的答案！
""")


