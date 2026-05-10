import json
import os

def inject_data(domain_slug, questions):
    file_path = 'c:/projects/roadmap/src/data/roadmap-data.json'
    
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    for domain in data:
        if domain['slug'] == domain_slug:
            # We replace the initial sample questions with the new high-quality ones
            # If it's a subsequent batch, we append
            if 'interviewVault' not in domain or len(domain['interviewVault']) < 10:
                domain['interviewVault'] = questions
            else:
                domain['interviewVault'].extend(questions)
            break
            
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2)

if __name__ == "__main__":
    # This will be called with dynamic data
    pass
