# 01 - Python 基礎語法

學習 Python 的基本語法和核心概念

---

## 📚 學習內容

| 檔案 | 內容 | 重點 |
|------|------|------|
| `01_hello_world.py` | Hello World | print, 變數, f-string |
| `02_variables.py` | 變數與資料型別 | int, float, str, bool |
| `03_operators.py` | 運算子 | 算術, 比較, 邏輯運算 |
| `04_control_flow.py` | 控制流程 | if-elif-else |
| `05_loops.py` | 迴圈 | for, while, break, continue |

---

## 🎯 學習目標

完成本章節後，你應該能夠：
- ✅ 使用 print() 輸出內容
- ✅ 建立和使用變數
- ✅ 理解不同的資料型別
- ✅ 使用各種運算子
- ✅ 寫出條件判斷
- ✅ 使用 for 和 while 迴圈

---

## 🚀 快速開始

```bash
# 執行第一個程式
python 01_hello_world.py

# 按順序執行所有範例
python 01_hello_world.py
python 02_variables.py
python 03_operators.py
python 04_control_flow.py
python 05_loops.py
```

---

## 💡 核心概念

### 1. 變數（Variables）

```python
# 變數命名規則
name = "Alice"          # 好的命名
user_age = 25           # 使用底線分隔
MAX_SIZE = 100          # 常數用大寫

# 不好的命名
# 1name = "Bob"         # 不能以數字開頭
# user-age = 30         # 不能使用連字號
```

### 2. 資料型別（Data Types）

```python
# 整數
age = 25

# 浮點數
price = 19.99

# 字串
name = "Python"

# 布林值
is_student = True
```

### 3. 運算子（Operators）

```python
# 算術運算
+  加法
-  減法
*  乘法
/  除法
// 整數除法
%  餘數
** 次方

# 比較運算
==  等於
!=  不等於
>   大於
<   小於
>=  大於等於
<=  小於等於

# 邏輯運算
and  且
or   或
not  非
```

### 4. 控制流程（Control Flow）

```python
# if-elif-else
if condition:
    # 條件成立執行
elif another_condition:
    # 另一個條件成立執行
else:
    # 都不成立執行
```

### 5. 迴圈（Loops）

```python
# for 迴圈
for i in range(5):
    print(i)

# while 迴圈
while condition:
    # 持續執行
```

---

## 🎓 學習重點

### 變數命名規範
- 使用有意義的名稱
- 使用小寫字母和底線
- 常數使用大寫
- 避免使用 Python 關鍵字

### Python 之禪
```python
import this
```

執行上面的程式碼看看 Python 的設計哲學！

---

## 📝 練習題

### 練習 1: Hello, 你的名字
寫一個程式，印出你的名字、年齡和居住城市。

```python
# 你的程式碼
name = "你的名字"
# ...
```

### 練習 2: 計算機
寫一個簡單的計算機，計算兩個數字的加減乘除。

```python
a = 10
b = 3
# 印出所有運算結果
```

### 練習 3: 成績判定
根據分數判斷等級：
- 90+ : A
- 80-89 : B
- 70-79 : C
- 60-69 : D
- < 60 : F

```python
score = 85
# 判斷並印出等級
```

### 練習 4: 九九乘法表
使用迴圈印出九九乘法表。

```python
# 使用巢狀迴圈
for i in range(1, 10):
    for j in range(1, 10):
        # 你的程式碼
```

---

## 🐛 常見錯誤

### 1. 縮排錯誤
```python
# 錯誤
if True:
print("Hello")  # IndentationError

# 正確
if True:
    print("Hello")
```

### 2. 變數未定義
```python
# 錯誤
print(x)  # NameError: name 'x' is not defined

# 正確
x = 10
print(x)
```

### 3. 型別錯誤
```python
# 錯誤
"5" + 3  # TypeError

# 正確
int("5") + 3  # 8
"5" + str(3)  # "53"
```

---

## 🔗 相關資源

- [Python 官方教學](https://docs.python.org/zh-tw/3/tutorial/)
- [Python 基礎語法](https://www.runoob.com/python3/python3-basic-syntax.html)

---

**下一章**: [02 - 資料結構](../02-data-structures/)


