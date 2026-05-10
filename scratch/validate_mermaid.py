import json
import re

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

# Find the web3 domain
web3_domain = None
for domain in data:
    if domain.get('id') == 'web3':
        web3_domain = domain
        break

if not web3_domain:
    print("Web3 domain not found")
    exit(1)

vault = web3_domain.get('interviewVault', [])

def check_mermaid(diagram, q_id):
    errors = []
    lines = diagram.split('\n')
    
    # Check if it's a flowchart or sequence diagram
    is_flowchart = any(line.strip().startswith('graph') or line.strip().startswith('flowchart') for line in lines)
    is_sequence = any(line.strip().startswith('sequenceDiagram') for line in lines)
    
    # 1. Check for unclosed quotes
    for i, line in enumerate(lines):
        if line.count('"') % 2 != 0:
            errors.append(f"Line {i+1}: Unclosed double quotes")
            
    # 2. Check for invalid arrows in flowchart
    if is_flowchart:
        for i, line in enumerate(lines):
            # '->' is invalid in flowchart (should be -->)
            if '->' in line and '-->' not in line and '-.->' not in line and '==>' not in line:
                # Check if it's not part of a label
                if not re.search(r'["\'].*->.*["\']', line):
                    errors.append(f"Line {i+1}: Found '->' in flowchart. Use '-->' instead.")
            
    # 3. Check for special characters in node labels without quotes
    if is_flowchart:
        for i, line in enumerate(lines):
            # Look for patterns like ID[Label with (Parentheses)]
            match = re.search(r'(\w+)\[([^\]]+)\]', line)
            if match:
                label = match.group(2)
                if ('(' in label or ')' in label) and not (label.startswith('"') and label.endswith('"')):
                    errors.append(f"Line {i+1}: Label with special characters should be in quotes: {label}")
                    
    # 4. Check for subgraph without end
    if is_flowchart:
        subgraph_count = sum(1 for line in lines if line.strip().startswith('subgraph'))
        end_count = sum(1 for line in lines if line.strip() == 'end')
        # This is a rough check, might have false positives if 'end' is in a label
        if subgraph_count > end_count:
             errors.append(f"Mismatch: {subgraph_count} subgraphs but only {end_count} 'end' statements.")

    return errors

print(f"Checking {len(vault)} questions in Web3...")
found_errors = 0
for q in vault:
    diagram = q.get('diagram')
    if diagram:
        errors = check_mermaid(diagram, q.get('id'))
        if errors:
            found_errors += 1
            print(f"ID: {q.get('id')}")
            for err in errors:
                print(f"  - {err}")
            print("-" * 20)

print(f"Total questions with potential errors: {found_errors}")
