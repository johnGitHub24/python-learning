import math
from datetime import datetime as dt


def circle_area(radius: float) -> float:
    # 示範匯入內建模組後使用常數與方法
    return math.pi * radius * radius


if __name__ == "__main__":
    # 直接執行此檔案時的示例輸出
    print(f"Area r=3: {circle_area(3):.2f}")
    print("Now:", dt.now().isoformat(timespec="seconds"))


