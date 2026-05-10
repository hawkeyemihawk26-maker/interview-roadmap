import json
import re

file_path = r'c:\projects\roadmap\src\data\roadmap-data.json'

with open(file_path, 'r', encoding='utf8') as f:
    data = json.load(f)

# Find mobile-app-development
mobile_dev = None
for domain in data:
    if domain.get('slug') == 'mobile-app-development':
        mobile_dev = domain
        break

if not mobile_dev:
    print("Domain not found")
    exit(1)

questions = mobile_dev.get('interviewVault', [])
print(f"Found {len(questions)} questions.")

fixed_count = 0
for q in questions:
    answer = q.get('answer', '')
    if '```mermaid' in answer:
        lines = answer.split('\n')
        new_lines = []
        changed = False
        for line in lines:
            # Check if it's a subgraph line with parentheses and no quotes
            if 'subgraph' in line and '(' in line and ')' in line and '"' not in line and "'" not in line:
                # Extract the part after subgraph
                parts = line.split('subgraph', 1)
                indent = parts[0]
                rest = parts[1].strip()
                
                # Wrap the rest in quotes
                new_line = f'{indent}subgraph "{rest}"'
                print(f"Fixing in {q['id']}: '{line.strip()}' -> '{new_line.strip()}'")
                new_lines.append(new_line)
                changed = True
            else:
                new_lines.append(line)
        
        if changed:
            q['answer'] = '\n'.join(new_lines)
            fixed_count += 1

print(f"Fixed {fixed_count} questions.")

if fixed_count > 0:
    with open(file_path, 'w', encoding='utf8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("Saved file.")
else:
    print("No fixes needed.")
