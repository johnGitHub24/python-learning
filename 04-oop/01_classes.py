"""
物件導向 01: 類別與物件
學習 Python 的物件導向程式設計
"""

print("=" * 60)
print("Python 物件導向程式設計（OOP）")
print("=" * 60)
print()

# ==================== 1. 定義類別 ====================

print("1️⃣ 定義第一個類別")
print("-" * 60)

class Dog:
    """狗狗類別（這是 docstring）"""
    
    # 類別變數（所有實例共享）
    species = "Canis familiaris"
    
    def __init__(self, name, age):
        """建構子：建立物件時自動執行"""
        self.name = name  # 實例變數
        self.age = age
    
    def bark(self):
        """實例方法"""
        return f"{self.name} says: Woof! Woof!"
    
    def get_info(self):
        """取得資訊"""
        return f"{self.name} is {self.age} years old"

# 建立物件（實例化）
dog1 = Dog("Buddy", 3)
dog2 = Dog("Max", 5)

print(dog1.bark())
print(dog2.bark())
print(dog1.get_info())
print(dog2.get_info())
print()

# ==================== 2. 建構子 __init__ ====================

print("2️⃣ 建構子（__init__）")
print("-" * 60)

class Person:
    def __init__(self, name, age, city="Unknown"):
        """建構子可以有預設參數"""
        self.name = name
        self.age = age
        self.city = city
        print(f"✅ 建立了 Person: {name}")
    
    def introduce(self):
        return f"我是 {self.name}，{self.age} 歲，住在 {self.city}"

person1 = Person("Alice", 25, "Taipei")
person2 = Person("Bob", 30)  # city 使用預設值

print(person1.introduce())
print(person2.introduce())
print()

# ==================== 3. 類別變數 vs 實例變數 ====================

print("3️⃣ 類別變數 vs 實例變數")
print("-" * 60)

class Counter:
    # 類別變數（所有實例共享）
    total_count = 0
    
    def __init__(self, name):
        # 實例變數（每個實例獨立）
        self.name = name
        self.count = 0
        Counter.total_count += 1  # 增加總計數
    
    def increment(self):
        self.count += 1

# 建立多個實例
c1 = Counter("Counter1")
c2 = Counter("Counter2")

c1.increment()
c1.increment()
c2.increment()

print(f"{c1.name}: count = {c1.count}")
print(f"{c2.name}: count = {c2.count}")
print(f"總共建立了 {Counter.total_count} 個 Counter")
print()

# ==================== 4. 實例方法、類別方法、靜態方法 ====================

print("4️⃣ 不同類型的方法")
print("-" * 60)

class MathUtils:
    
    def __init__(self, name):
        self.name = name
    
    # 實例方法（需要 self）
    def instance_method(self):
        return f"這是實例方法，我是 {self.name}"
    
    # 類別方法（使用 @classmethod）
    @classmethod
    def class_method(cls):
        return f"這是類別方法，類別名: {cls.__name__}"
    
    # 靜態方法（使用 @staticmethod）
    @staticmethod
    def static_method(x, y):
        return f"這是靜態方法，{x} + {y} = {x + y}"

math = MathUtils("Calculator")
print(math.instance_method())
print(MathUtils.class_method())
print(MathUtils.static_method(5, 3))
print()

# ==================== 5. 私有屬性 ====================

print("5️⃣ 私有屬性（名稱前加__）")
print("-" * 60)

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # 公開屬性
        self.__balance = balance    # 私有屬性（名稱前加 __）
    
    def deposit(self, amount):
        """存款"""
        if amount > 0:
            self.__balance += amount
            return f"✅ 存入 {amount}，餘額: {self.__balance}"
        return "❌ 金額必須大於 0"
    
    def get_balance(self):
        """取得餘額"""
        return self.__balance

account = BankAccount("Alice", 1000)
print(account.deposit(500))
print(f"餘額: {account.get_balance()}")
# print(account.__balance)  # ❌ 會出錯（私有屬性）
print()

# ==================== 6. 屬性裝飾器（@property）====================

print("6️⃣ 屬性裝飾器（@property）")
print("-" * 60)

class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        """取得半徑"""
        return self._radius
    
    @radius.setter
    def radius(self, value):
        """設定半徑（含驗證）"""
        if value > 0:
            self._radius = value
        else:
            print("❌ 半徑必須大於 0")
    
    @property
    def area(self):
        """計算面積（唯讀屬性）"""
        return 3.14159 * (self._radius ** 2)

circle = Circle(5)
print(f"半徑: {circle.radius}")
print(f"面積: {circle.area:.2f}")

circle.radius = 10  # 使用 setter
print(f"新半徑: {circle.radius}")
print(f"新面積: {circle.area:.2f}")
print()

# ==================== 7. 魔術方法（Magic Methods）====================

print("7️⃣ 魔術方法（__xxx__）")
print("-" * 60)

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    
    def __str__(self):
        """定義 str() 和 print() 的輸出"""
        return f"Point({self.x}, {self.y})"
    
    def __repr__(self):
        """定義物件的官方表示"""
        return f"Point(x={self.x}, y={self.y})"
    
    def __add__(self, other):
        """定義 + 運算子"""
        return Point(self.x + other.x, self.y + other.y)
    
    def __eq__(self, other):
        """定義 == 運算子"""
        return self.x == other.x and self.y == other.y

p1 = Point(1, 2)
p2 = Point(3, 4)
p3 = p1 + p2  # 使用 __add__

print(f"p1 = {p1}")
print(f"p2 = {p2}")
print(f"p1 + p2 = {p3}")
print(f"p1 == p2: {p1 == p2}")
print()

# ==================== 8. 繼承（Inheritance）====================

print("8️⃣ 繼承")
print("-" * 60)

class Animal:
    """父類別"""
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        return f"{self.name} makes a sound"

class Cat(Animal):
    """子類別繼承 Animal"""
    def speak(self):
        """覆寫父類別的方法"""
        return f"{self.name} says: Meow!"

class Duck(Animal):
    """另一個子類別"""
    def speak(self):
        return f"{self.name} says: Quack!"

cat = Cat("Kitty")
duck = Duck("Donald")

print(cat.speak())
print(duck.speak())
print()

# ==================== 9. 多重繼承 ====================

print("9️⃣ 多重繼承")
print("-" * 60)

class Flyable:
    def fly(self):
        return "I can fly! 🦅"

class Swimmable:
    def swim(self):
        return "I can swim! 🏊"

class Duck(Flyable, Swimmable):
    """鴨子既會飛又會游泳"""
    def quack(self):
        return "Quack! 🦆"

duck = Duck()
print(duck.fly())
print(duck.swim())
print(duck.quack())
print()

# ==================== 10. 實戰範例：Todo 類別 ====================

print("🔟 實戰範例：Todo 管理類別")
print("-" * 60)

class Todo:
    """待辦事項類別"""
    
    def __init__(self, task, priority="medium"):
        self.task = task
        self.priority = priority
        self.completed = False
    
    def complete(self):
        """標記為完成"""
        self.completed = True
    
    def __str__(self):
        status = "✅" if self.completed else "⬜"
        priority_emoji = {"low": "🔵", "medium": "🟡", "high": "🔴"}
        emoji = priority_emoji.get(self.priority, "⚪")
        return f"{status} {emoji} {self.task}"

# 使用 Todo 類別
todos = [
    Todo("學習 Python", "high"),
    Todo("寫作業", "medium"),
    Todo("運動", "low")
]

print("待辦事項:")
for todo in todos:
    print(f"  {todo}")

todos[0].complete()  # 完成第一個任務

print("\n更新後:")
for todo in todos:
    print(f"  {todo}")
print()

# ==================== 學習總結 ====================

print("=" * 60)
print("💡 學習重點總結")
print("=" * 60)
print("""
1. 類別定義:
   class ClassName:
       def __init__(self, ...):
           self.attribute = value

2. 重要概念:
   - self: 指向實例本身
   - __init__: 建構子
   - 實例變數: self.xxx
   - 類別變數: 直接定義在類別中

3. 方法類型:
   - 實例方法: def method(self)
   - 類別方法: @classmethod def method(cls)
   - 靜態方法: @staticmethod def method()

4. 繼承:
   class Child(Parent):
       # 子類別可以覆寫父類別的方法

5. 魔術方法:
   - __init__: 建構子
   - __str__: print() 輸出
   - __add__: + 運算
   - __eq__: == 比較

OOP 四大特性:
✅ 封裝（Encapsulation）
✅ 繼承（Inheritance）
✅ 多型（Polymorphism）
✅ 抽象（Abstraction）

恭喜！你已掌握 Python OOP 基礎！
""")

# ==================== 練習題 ====================

print("\n" + "=" * 60)
print("🎯 練習題")
print("=" * 60)
print("""
1. 建立一個 Book 類別:
   - 屬性: title, author, pages
   - 方法: get_info() 回傳書籍資訊

2. 建立一個 Student 類別:
   - 屬性: name, grades (成績列表)
   - 方法: add_grade(score) 新增成績
   - 方法: get_average() 計算平均成績

3. 建立一個 Rectangle 類別:
   - 屬性: width, height
   - 方法: area() 計算面積
   - 方法: perimeter() 計算周長
   - 實作 __str__ 魔術方法

試著完成這些練習！
""")


