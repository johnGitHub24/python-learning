app_name = "Python Basics"  # 字串
major_version = 1  # 整數
minor_version = 0
release_year = 2025
pi_approx = 3.14159  # 浮點數
is_released = True  # 布林值

print(f"App: {app_name} v{major_version}.{minor_version} ({release_year})")
print(f"Pi ≈ {pi_approx}")
print(f"Released: {is_released}")

# 重新指派顯示動態型別（相同變數可改不同型別的值）
user_count = 10
print(f"Initial user_count: {user_count} (type: {type(user_count).__name__})")
user_count = "ten"
print(f"Reassigned user_count: {user_count} (type: {type(user_count).__name__})")

"""
Python 基礎 02: 變數與資料型別
學習 Python 的基本資料型別
"""

print("=" * 60)
print("Python 變數與資料型別")
print("=" * 60)
print()

# ==================== 1. 整數（Integer）====================

print("1️⃣ 整數（int）")
print("-" * 60)

age = 25
count = 100
negative = -50

print(f"age = {age}, 型別: {type(age)}")
print(f"count = {count}, 型別: {type(count)}")
print(f"negative = {negative}, 型別: {type(negative)}")
print()

# ==================== 2. 浮點數（Float）====================

print("2️⃣ 浮點數（float）")
print("-" * 60)

price = 19.99
pi = 3.14159
scientific = 1.5e2  # 1.5 × 10^2 = 150.0

print(f"price = {price}, 型別: {type(price)}")
print(f"pi = {pi}, 型別: {type(pi)}")
print(f"scientific = {scientific}, 型別: {type(scientific)}")
print()

# ==================== 3. 字串（String）====================

print("3️⃣ 字串（str）")
print("-" * 60)

name = "Alice"
city = 'Taipei'
multiline = """這是
多行
字串"""

print(f"name = {name}, 型別: {type(name)}")
print(f"city = {city}, 型別: {type(city)}")
print(f"長度: len(name) = {len(name)}")
print()

# 字串操作
print("字串操作:")
print(f"大寫: {name.upper()}")
print(f"小寫: {name.lower()}")
print(f"替換: {'Hello World'.replace('World', 'Python')}")
print(f"分割: {'a,b,c'.split(',')}")
print()

# ==================== 4. 布林值（Boolean）====================

print("4️⃣ 布林值（bool）")
print("-" * 60)

is_student = True
has_license = False

print(f"is_student = {is_student}, 型別: {type(is_student)}")
print(f"has_license = {has_license}, 型別: {type(has_license)}")
print()

# 布林運算
print("布林運算:")
print(f"True and False = {True and False}")
print(f"True or False = {True or False}")
print(f"not True = {not True}")
print()

# ==================== 5. None（空值）====================

print("5️⃣ None（空值）")
print("-" * 60)

empty = None
print(f"empty = {empty}, 型別: {type(empty)}")
print(f"empty is None: {empty is None}")
print()

# ==================== 6. 型別轉換 ====================

print("6️⃣ 型別轉換")
print("-" * 60)

# 字串 → 整數
str_num = "123"
int_num = int(str_num)
print(f"'{str_num}' → {int_num} (型別: {type(int_num)})")

# 整數 → 字串
num = 456
str_num = str(num)
print(f"{num} → '{str_num}' (型別: {type(str_num)})")

# 字串 → 浮點數
str_float = "3.14"
float_num = float(str_float)
print(f"'{str_float}' → {float_num} (型別: {type(float_num)})")

# 整數 → 布林值
print(f"int(0) → bool = {bool(0)}")  # False
print(f"int(1) → bool = {bool(1)}")  # True
print()

# ==================== 7. 變數命名規則 ====================

print("7️⃣ 變數命名規則")
print("-" * 60)

# ✅ 好的命名
user_name = "Bob"
total_price = 100
MAX_SIZE = 1000  # 常數用大寫

# ❌ 不好的命名（不要這樣寫）
# 1name = "Error"      # 不能以數字開頭
# user-name = "Error"  # 不能用連字號
# class = "Error"      # 不能用保留字

print("✅ 好的命名範例:")
print(f"  user_name = {user_name}")
print(f"  total_price = {total_price}")
print(f"  MAX_SIZE = {MAX_SIZE}")
print()

# ==================== 8. 多重賦值 ====================

print("8️⃣ 多重賦值")
print("-" * 60)

# 同時賦值多個變數
x, y, z = 1, 2, 3
print(f"x={x}, y={y}, z={z}")

# 交換變數（Python 特有的優雅寫法）
a, b = 10, 20
print(f"交換前: a={a}, b={b}")
a, b = b, a
print(f"交換後: a={a}, b={b}")
print()

# ==================== 9. 檢查型別 ====================

print("9️⃣ 檢查型別")
print("-" * 60)

value = 42
print(f"value = {value}")
print(f"type(value) = {type(value)}")
print(f"isinstance(value, int) = {isinstance(value, int)}")
print(f"isinstance(value, str) = {isinstance(value, str)}")
print()

# ==================== 10. 常用內建函數 ====================

print("🔟 常用內建函數")
print("-" * 60)

numbers = [1, 2, 3, 4, 5]
print(f"numbers = {numbers}")
print(f"len(numbers) = {len(numbers)}")  # 長度
print(f"sum(numbers) = {sum(numbers)}")  # 總和
print(f"max(numbers) = {max(numbers)}")  # 最大值
print(f"min(numbers) = {min(numbers)}")  # 最小值
print()

# ==================== 學習總結 ====================

print("=" * 60)
print("💡 學習重點總結")
print("=" * 60)
print("""
1. Python 主要資料型別:
   - int（整數）
   - float（浮點數）
   - str（字串）
   - bool（布林值）
   - None（空值）

2. 型別轉換:
   - int(), float(), str(), bool()

3. 變數命名:
   - 使用小寫字母和底線
   - 常數使用大寫
   - 有意義的名稱

4. 實用函數:
   - type() - 取得型別
   - len() - 取得長度
   - isinstance() - 檢查型別

下一個範例: 03_operators.py（運算子）
""")

# ==================== 練習題 ====================

print("\n" + "=" * 60)
print("🎯 練習題")
print("=" * 60)
print("""
1. 建立變數存放你的個人資訊:
   - name（姓名）
   - age（年齡）
   - height（身高，浮點數）
   - is_student（是否為學生，布林值）

2. 練習型別轉換:
   - 將字串 "100" 轉換為整數並 +50
   - 將整數 456 轉換為字串並與 "789" 連接

3. 使用 f-string 印出:
   "我叫 {name}，今年 {age} 歲，身高 {height} 公分"

試著在下面寫出你的答案！
""")


