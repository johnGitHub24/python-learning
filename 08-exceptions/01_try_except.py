def safe_divide(a: float, b: float) -> float:
    # 例外處理結構：try/except/finally
    # - 捕捉 ZeroDivisionError，回傳無窮大表示異常結果
    # - finally 保證收尾動作一定會執行（本例無特別資源釋放）
    try:
        return a / b
    except ZeroDivisionError as e:
        print("Cannot divide by zero:", e)
        return float("inf")
    finally:
        # Always runs
        pass


if __name__ == "__main__":
    print(safe_divide(10, 2))
    print(safe_divide(10, 0))


