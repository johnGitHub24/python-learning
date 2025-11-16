from pathlib import Path


BASE = Path(__file__).parent
text_path = BASE / "sample.txt"

# 寫入純文字（覆蓋寫入）
text_path.write_text("Hello File IO!\nLine 2\n", encoding="utf-8")
print("Wrote:", text_path)

# 讀取純文字
content = text_path.read_text(encoding="utf-8")
print("Content:\n", content)


