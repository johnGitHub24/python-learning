class ConfigError(Exception):
    """自訂例外：設定無效時拋出"""


def load_config(config: dict) -> dict:
    # 驗證必要設定，否則拋出自訂例外
    if "host" not in config:
        raise ConfigError("missing 'host'")
    if "port" not in config or not isinstance(config["port"], int):
        raise ConfigError("invalid 'port'")
    return config


if __name__ == "__main__":
    try:
        load_config({"host": "localhost", "port": "8080"})
    except ConfigError as e:
        print("Config error:", e)
    else:
        print("Config loaded")


