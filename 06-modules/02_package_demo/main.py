from . import util


def main() -> None:
    # 示範同套件相對匯入的使用方式
    print(util.shout("hello package"))
    print("2 + 3 =", util.add(2, 3))


if __name__ == "__main__":
    main()


