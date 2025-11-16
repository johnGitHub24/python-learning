"""
Python 基礎 04: 控制流程
學習 if-elif-else 條件判斷
"""

print("=" * 60)
print("Python 控制流程")
print("=" * 60)
print()

# ==================== 1. 基本 if 語句 ====================

print("1️⃣ 基本 if 語句")
print("-" * 60)

age = 20

if age >= 18:
    print(f"年齡 {age}，已成年 ✅")

print()

# ==================== 2. if-else ====================

print("2️⃣ if-else")
print("-" * 60)

score = 75

if score >= 60:
    print(f"分數 {score}，及格 ✅")
else:
    print(f"分數 {score}，不及格 ❌")

print()

# ==================== 3. if-elif-else ====================

print("3️⃣ if-elif-else（多條件）")
print("-" * 60)

score = 85

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"分數 {score} → 等級 {grade}")
print()

# ==================== 4. 巢狀 if ====================

print("4️⃣ 巢狀 if（if 裡面還有 if）")
print("-" * 60)

age = 25
has_ticket = True

if age >= 18:
    print("✅ 年齡符合")
    if has_ticket:
        print("✅ 有門票")
        print("→ 可以進場！")
    else:
        print("❌ 沒有門票")
        print("→ 無法進場")
else:
    print("❌ 年齡不符")
    print("→ 無法進場")

print()

# ==================== 5. 多條件判斷 ====================

print("5️⃣ 多條件判斷（and / or）")
print("-" * 60)

temperature = 28
is_raining = False

# and（兩個條件都要滿足）
if temperature > 25 and not is_raining:
    print("天氣很好，適合出門！☀️")

# or（至少一個條件滿足）
if temperature < 10 or temperature > 35:
    print("極端天氣！")
else:
    print("天氣適中")

print()

# ==================== 6. 三元運算子 ====================

print("6️⃣ 三元運算子（簡化的 if-else）")
print("-" * 60)

age = 17

# 傳統寫法
if age >= 18:
    status = "成年"
else:
    status = "未成年"
print(f"傳統寫法: {status}")

# 三元運算子（一行完成）
status = "成年" if age >= 18 else "未成年"
print(f"三元運算子: {status}")
print()

# ==================== 7. 實用範例 ====================

print("7️⃣ 實用範例")
print("-" * 60)

# 範例 1: 成績等級判定
print("範例 1: 成績等級判定")
score = 92

if score >= 90:
    print(f"  {score} 分 → A 級（優秀）")
elif score >= 80:
    print(f"  {score} 分 → B 級（良好）")
elif score >= 70:
    print(f"  {score} 分 → C 級（及格）")
elif score >= 60:
    print(f"  {score} 分 → D 級（勉強及格）")
else:
    print(f"  {score} 分 → F 級（不及格）")
print()

# 範例 2: BMI 判定
print("範例 2: BMI 判定")
height = 1.75
weight = 70
bmi = weight / (height ** 2)

print(f"  BMI: {bmi:.1f}")
if bmi < 18.5:
    print("  → 體重過輕")
elif bmi < 24:
    print("  → 正常範圍")
elif bmi < 27:
    print("  → 過重")
elif bmi < 30:
    print("  → 輕度肥胖")
else:
    print("  → 中度肥胖")
print()

# 範例 3: 閏年判定
print("範例 3: 閏年判定")
year = 2024

is_leap = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if is_leap:
    print(f"  {year} 是閏年 ✅")
else:
    print(f"  {year} 不是閏年 ❌")
print()

# ==================== 8. 常見模式 ====================

print("8️⃣ 常見模式")
print("-" * 60)

# 模式 1: 驗證輸入
value = 50
if value < 0 or value > 100:
    print("❌ 數值必須在 0-100 之間")
else:
    print(f"✅ 數值 {value} 有效")
print()

# 模式 2: 預設值
username = ""  # 空字串
display_name = username if username else "訪客"
print(f"顯示名稱: {display_name}")
print()

# 模式 3: 多條件判斷
hour = 14
if 5 <= hour < 12:
    greeting = "早安"
elif 12 <= hour < 18:
    greeting = "午安"
elif 18 <= hour < 22:
    greeting = "晚安"
else:
    greeting = "夜深了"

print(f"現在 {hour} 點 → {greeting}")
print()

# ==================== 9. 真值判斷 ====================

print("9️⃣ 真值判斷（Truthy / Falsy）")
print("-" * 60)

print("以下值被視為 False:")
print(f"  False: {bool(False)}")
print(f"  None: {bool(None)}")
print(f"  0: {bool(0)}")
print(f"  空字串 '': {bool('')}")
print(f"  空列表 []: {bool([])}")
print(f"  空字典 {{}}: {bool({})}")
print()

print("其他值都是 True:")
print(f"  True: {bool(True)}")
print(f"  1: {bool(1)}")
print(f"  'Hello': {bool('Hello')}")
print(f"  [1, 2, 3]: {bool([1, 2, 3])}")
print()

# 實用應用
data = []
if data:
    print("有資料")
else:
    print("沒有資料 → 這個會被印出")
print()

# ==================== 學習總結 ====================

print("=" * 60)
print("💡 學習重點總結")
print("=" * 60)
print("""
1. if 語句結構:
   if 條件:
       程式碼（注意縮排！）

2. if-elif-else:
   - 按順序檢查條件
   - 只執行第一個符合的
   - else 是可選的

3. 多條件判斷:
   - and: 兩個都要成立
   - or: 至少一個成立
   - not: 反轉條件

4. 三元運算子:
   值1 if 條件 else 值2

5. 真值判斷:
   - False, None, 0, '', [], {} 為 False
   - 其他都是 True

重點: Python 用縮排來表示程式碼區塊！

下一個範例: 05_loops.py（迴圈）
""")

# ==================== 練習題 ====================

print("\n" + "=" * 60)
print("🎯 練習題")
print("=" * 60)
print("""
1. 寫一個程式判斷數字是正數、負數還是零

2. 判斷一個數字是否為偶數

3. 根據月份判斷季節:
   12, 1, 2 → 冬天
   3, 4, 5 → 春天
   6, 7, 8 → 夏天
   9, 10, 11 → 秋天

4. 判斷三角形類型:
   給定三個邊長 a, b, c
   - 三邊相等 → 正三角形
   - 兩邊相等 → 等腰三角形
   - 三邊都不等 → 不等邊三角形

試著在下面寫出你的答案！
""")


