class FileOpener:
    def __init__(self, path: str, mode: str = "w", encoding: str = "utf-8"):
        # 紀錄開啟檔案所需的參數（延後到 __enter__ 再實際開啟）
        self.path = path
        self.mode = mode
        self.encoding = encoding
        self.file = None

    def __enter__(self):
        # 進入 with 區塊時自動開啟檔案並回傳檔案物件
        self.file = open(self.path, self.mode, encoding=self.encoding)
        return self.file

    def __exit__(self, exc_type, exc, tb):
        # 離開 with 區塊時一定會被呼叫，確保檔案被關閉
        if self.file:
            self.file.close()
        # suppress only if no exception
        return False


if __name__ == "__main__":
    # 使用自訂情境管理器，確保資源正確釋放
    with FileOpener("advanced_demo.txt") as f:
        f.write("Hello from context manager!\n")
    print("Wrote advanced_demo.txt")


