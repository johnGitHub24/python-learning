from functools import wraps
import time


# timed 裝飾器：量測被裝飾函式執行時間（毫秒），並在結束時印出
# - 使用 wraps 維持原函式的 __name__、__doc__ 等屬性
def timed(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()  # 高解析度計時器，適合效能量測
        try:
            return func(*args, **kwargs)
        finally:
            elapsed = (time.perf_counter() - start) * 1000
            print(f"{func.__name__} took {elapsed:.2f} ms")
    return wrapper


@timed
def compute():
    # 範例負載：累加平方，模擬需要量測的工作
    return sum(i * i for i in range(100_000))


if __name__ == "__main__":
    print("Result:", compute())


