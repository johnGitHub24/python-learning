def greet(name: str) -> str:
    # 具名參數 + 型別註記 + 回傳字串
    return f"Hello, {name}!"


def add(a: float, b: float) -> float:
    # 簡單純函式（pure function）：相同輸入保證相同輸出
    return a + b


def repeat(text: str, times: int = 1, sep: str = " ") -> str:
    # 預設參數與命名參數（keyword arguments）
    return sep.join([text] * times)


if __name__ == "__main__":
    print(greet("Alice"))
    print(add(2, 3.5))
    print(repeat("Hi", times=3, sep="-"))


