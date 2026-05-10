import os
import csv
import json
import re

def slugify(text):
    text = text.lower()
    text = re.sub(r'[^a-z0-9]+', '-', text)
    return text.strip('-')

def main():
    base_dir = 'interview-company-wise-problems'
    output_dir = os.path.join('src', 'data', 'companies')
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    companies = []
    
    for item in os.listdir(base_dir):
        item_path = os.path.join(base_dir, item)
        if os.path.isdir(item_path) and not item.startswith('.'):
            company_name = item
            slug = slugify(company_name)
            
            csv_path = os.path.join(item_path, '5. All.csv')
            if not os.path.exists(csv_path):
                # Fallback to any CSV if '5. All.csv' is missing
                csv_files = [f for f in os.listdir(item_path) if f.endswith('.csv')]
                if csv_files:
                    csv_path = os.path.join(item_path, csv_files[0])
                else:
                    print(f"No CSV found for {company_name}")
                    continue
                    
            print(f"Processing {company_name}...")
            
            questions = []
            try:
                with open(csv_path, mode='r', encoding='utf-8') as f:
                    reader = csv.DictReader(f)
                    for row in reader:
                        questions.append({
                            'difficulty': row.get('Difficulty', ''),
                            'title': row.get('Title', ''),
                            'frequency': row.get('Frequency', ''),
                            'acceptance': row.get('Acceptance Rate', ''),
                            'link': row.get('Link', ''),
                            'topics': row.get('Topics', '')
                        })
            except Exception as e:
                print(f"Error reading {csv_path}: {e}")
                continue
                
            # Save company data
            company_data = {
                'name': company_name,
                'slug': slug,
                'questions': questions
            }
            
            with open(os.path.join(output_dir, f"{slug}.json"), 'w', encoding='utf-8') as f:
                json.dump(company_data, f, indent=2)
                
            companies.append({
                'name': company_name,
                'slug': slug,
                'count': len(questions)
            })
            
    # Save master list
    with open(os.path.join('src', 'data', 'companies.json'), 'w', encoding='utf-8') as f:
        json.dump(companies, f, indent=2)
        
    print(f"Successfully processed {len(companies)} companies.")

if __name__ == '__main__':
    main()
