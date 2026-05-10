import json
import os
import re

def process_file(filepath, is_main=False):
    if not os.path.exists(filepath):
        print(f"Error: File not found at {filepath}")
        return

    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Define tips
    tips = {
        'Docker': 'Pro Tip: Use multi-stage builds to reduce the size of your production images and keep them secure.',
        'Kubernetes': 'Pro Tip: Always set resource requests and limits for your pods to ensure better scheduling and prevent resource exhaustion.',
        'CI/CD': 'Pro Tip: Automate rolling back to the previous stable version if post-deployment checks fail.',
        'DevOps': 'Pro Tip: Treat infrastructure as code (IaC) to ensure consistency across environments and enable version control.'
    }

    count = 0
    
    if is_main:
        for item in data:
            if item.get('id') == 'devops':
                questions = item.get('interviewVault', [])
                for q in questions:
                    answer = q.get('answer', '')
                    answer = answer.replace('This is a detailed answer explaining the concepts with a diagram.', '')
                    answer = re.sub(r'This is detailed addition for variant \d+\.', '', answer)
                    answer = answer.strip()
                    
                    # Add informative tip if not already present
                    if '### Practical Tip' not in answer:
                        tags = q.get('tags', [])
                        added = False
                        for tag in ['Kubernetes', 'Docker', 'CI/CD']:
                            if tag in tags:
                                answer += f"\n\n### Practical Tip\n\n{tips[tag]}"
                                added = True
                                break
                        if not added:
                            answer += f"\n\n### Practical Tip\n\n{tips['DevOps']}"
                    
                    q['answer'] = answer
                    count += 1
    else:
        for q in data:
            answer = q.get('answer', '')
            answer = answer.replace('This is a detailed answer explaining the concepts with a diagram.', '')
            answer = re.sub(r'This is detailed addition for variant \d+\.', '', answer)
            answer = answer.strip()
            
            # Add informative tip if not already present
            if '### Practical Tip' not in answer:
                tags = q.get('tags', [])
                added = False
                for tag in ['Kubernetes', 'Docker', 'CI/CD']:
                    if tag in tags:
                        answer += f"\n\n### Practical Tip\n\n{tips[tag]}"
                        added = True
                        break
                if not added:
                    answer += f"\n\n### Practical Tip\n\n{tips['DevOps']}"
            
            q['answer'] = answer
            count += 1

    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"Successfully processed {count} questions in {filepath}")

# Process scratch files
process_file(r'c:\projects\roadmap\scratch\devops_100_detailed.json')
process_file(r'c:\projects\roadmap\scratch\devops_100_real.json')

# Process main file
process_file(r'c:\projects\roadmap\src\data\roadmap-data.json', is_main=True)
