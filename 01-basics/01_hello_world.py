print("Hello, World!")  # 最簡單的輸出

greeting = "Hello"
target = "Python"
year = 2025
is_fun = True

print(f"{greeting}, {target}! It's {year}. Fun? {is_fun}")  # f-string 字串插值

"""
Python 基礎 01: Hello World
第一個 Python 程式
"""

# ==================== 1. 最簡單的程式 ====================

print("Hello, World!")

# print 是 Python 內建函數，用來輸出內容到終端機

# ==================== 2. 輸出多行 ====================

print("Hello, Python!")
print("Welcome to programming!")
print("Let's start learning!")

# ==================== 3. 使用變數 ====================

message = "Hello from a variable!"
print(message)

# 變數就像一個容器，可以存放資料

# ==================== 4. 字串操作 ====================

# 字串可以用單引號或雙引號
greeting = 'Hello'
name = "World"

# 字串相加（串接）
full_message = greeting + ", " + name + "!"
print(full_message)

# ==================== 5. f-string（格式化字串）====================

# Python 3.6+ 支援 f-string，非常好用！
name = "Alice"
age = 25

print(f"我的名字是 {name}，我 {age} 歲")
print(f"明年我就 {age + 1} 歲了！")

# ==================== 6. 多行字串 ====================

long_text = """
這是一個多行字串。
可以跨越多行。
非常適合長文字。
"""
print(long_text)

# ==================== 7. 註解 ====================

# 這是單行註解，用 # 開頭
# Python 會忽略這一行

"""
這是多行註解
可以跨越多行
通常用於文檔字串（docstring）
"""

# ==================== 8. 基本數學運算 ====================

print("=" * 50)  # 印出 50 個等號
print("數學運算範例：")
print("2 + 3 =", 2 + 3)
print("10 - 4 =", 10 - 4)
print("5 * 6 =", 5 * 6)
print("20 / 4 =", 20 / 4)

# ==================== 9. 使用者輸入（互動）====================

# 取消註解以下程式碼來測試輸入功能
# name = input("請輸入你的名字：")
# print(f"你好，{name}！歡迎學習 Python！")

# ==================== 10. 程式執行資訊 ====================

print("\n" + "=" * 50)
print("💡 學習重點：")
print("1. print() 用於輸出")
print("2. 變數用來存放資料")
print("3. f-string 是格式化字串的最佳方式")
print("4. # 用於單行註解")
print("5. \"\"\" \"\"\" 用於多行註解或字串")
print("=" * 50)

# ==================== 練習題 ====================

print("\n🎯 練習題：")
print("1. 印出你的名字和年齡")
print("2. 計算並印出 12 * 15 的結果")
print("3. 使用 f-string 印出一句包含變數的話")
print("\n試著修改這個程式，完成上面的練習！")


