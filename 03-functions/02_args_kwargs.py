def summarize(title: str, *items: str, **meta) -> None:
    # *items 會把多餘的位置參數收集成 tuple；**meta 會把多餘的命名參數收集成 dict
    print(f"== {title} ==")
    for idx, item in enumerate(items, start=1):
        print(f"{idx}. {item}")
    if meta:
        print("-- meta --")
        for k, v in meta.items():
            print(f"{k}: {v}")


def configure(host: str, port: int = 8080, **options) -> dict:
    # **options 提供彈性擴充設定，不破壞既有 API
    config = {"host": host, "port": port}
    config.update(options)
    return config


if __name__ == "__main__":
    summarize("Tasks", "learn", "code", "ship", owner="alice", priority="high")
    print(configure("localhost", debug=True, retries=3))


