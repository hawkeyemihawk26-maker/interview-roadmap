import json

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

domains_with_diagram_field = set()
for domain in data:
    name = domain.get('name')
    vault = domain.get('interviewVault', [])
    for q in vault:
        if 'diagram' in q:
            domains_with_diagram_field.add(name)
            break

print(f"Domains using separate 'diagram' field: {domains_with_diagram_field}")
