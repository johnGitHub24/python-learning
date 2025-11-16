from functools import wraps


def retry(times: int = 3):
    # 參數化裝飾器：允許呼叫者指定重試次數
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            last_exc = None
            for _ in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:  # noqa: BLE001 (示範用途，實務上可更精確地捕捉)
                    last_exc = e
            raise last_exc
        return wrapper
    return decorator


counter = {"fail": 0}


@retry(times=2)
def flaky():
    # 第一次呼叫故意失敗，第二次成功，示範 retry 行為
    counter["fail"] += 1
    if counter["fail"] < 2:
        raise RuntimeError("temporary failure")
    return "OK"


if __name__ == "__main__":
    print(flaky())


