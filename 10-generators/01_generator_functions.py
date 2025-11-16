def countdown(n: int):
    # 產生器函式：每次 yield 回傳當前值並暫停，下一次迭代從暫停處繼續
    while n > 0:
        yield n
        n -= 1


def fibonacci(limit: int):
    # 產生不超過指定上限的費波那契數列
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b


if __name__ == "__main__":
    print("Countdown:", list(countdown(5)))
    print("Fibonacci <= 50:", list(fibonacci(50)))


