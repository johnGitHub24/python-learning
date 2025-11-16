import json
from pathlib import Path


BASE = Path(__file__).parent
json_path = BASE / "data.json"

# 待序列化資料（dict / list / 基本型別皆可）
data = {"name": "Alice", "age": 30, "skills": ["python", "sql"]}

# 寫入 JSON：ensure_ascii=False 支援中文；indent=2 讓輸出更易讀
json_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("Wrote:", json_path)

# 讀取 JSON：read_text + json.loads 組合
loaded = json.loads(json_path.read_text(encoding="utf-8"))
print("Loaded:", loaded)


