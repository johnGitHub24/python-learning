import itertools as it


def window(seq, size):
    # 產生固定大小的滑動視窗，如 [1,2,3], [2,3,4], ...
    iters = [it.islice(seq, i, None) for i in range(size)]
    return zip(*iters)


if __name__ == "__main__":
    data = [1, 2, 3, 4, 5, 6]
    print("Accumulate sums:", list(it.accumulate(data)))  # 前綴和
    print("Cycle first 5:", list(it.islice(it.cycle([0, 1]), 5)))  # 循環序列
    print("Window size=3:", list(window(data, 3)))


