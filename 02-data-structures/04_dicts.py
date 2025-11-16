# Dict（字典）以 key 對應 value 的映射結構
user = {
    "id": 101,
    "name": "Alice",
    "city": "Taipei",
}
print("User:", user)

# 取值（若無則提供預設值）
print("Country:", user.get("country", "Taiwan"))

# 更新/合併
user["city"] = "Taichung"
user.update({"role": "admin"})
print("Updated user:", user)

# 迭代鍵值對
for key, value in user.items():
    print(f"{key} => {value}")


