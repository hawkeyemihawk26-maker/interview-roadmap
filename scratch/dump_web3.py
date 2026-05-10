import json
import os

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

if not os.path.exists(file_path):
    print(f"File not found: {file_path}")
    exit(1)

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

found = False
for domain in data:
    if domain.get('slug') == 'web3-blockchain':
        found = True
        print(f"Found domain: {domain.get('name')}")
        print(f"Keys: {list(domain.keys())}")
        print(f"interviewVault type: {type(domain.get('interviewVault'))}")
        if isinstance(domain.get('interviewVault'), list):
            print(f"interviewVault length: {len(domain.get('interviewVault'))}")
            if len(domain.get('interviewVault')) > 0:
                print(f"First question keys: {list(domain.get('interviewVault')[0].keys())}")
        break

if not found:
    print("Domain 'web3-blockchain' not found in JSON.")
