import json

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

for i, domain in enumerate(data):
    print(f"Index {i}: ID={domain.get('id')}, Slug={domain.get('slug')}, Name={domain.get('name')}")
