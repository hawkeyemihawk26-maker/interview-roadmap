import json
import os
import glob

def consolidate():
    scratch_dir = r'C:\Users\Sanjay\.gemini\antigravity\brain\a3a29366-bda0-4d6d-be6b-189c5d532b61\scratch'
    output_file = os.path.join(scratch_dir, 'ai_ml_all.json')
    
    all_questions = []
    seen_questions = set()
    
    # Files to include (AI/ML related)
    patterns = [
        'ai-ml-batch-*.json',
        'agentic-ai-batch-*.json',
        'ai-ml-fundamentals-batch-*.json',
        'gen-ai-llms-batch-*.json',
        'multi-modal-batch-*.json',
        'rag-2-batch-*.json'
    ]
    
    for pattern in patterns:
        files = glob.glob(os.path.join(scratch_dir, pattern))
        for file_path in files:
            with open(file_path, 'r', encoding='utf-8') as f:
                try:
                    data = json.load(f)
                    for q in data:
                        q_text = q['question'].strip().lower()
                        if q_text not in seen_questions:
                            all_questions.append(q)
                            seen_questions.add(q_text)
                except Exception as e:
                    print(f"Error reading {file_path}: {e}")
    
    # Re-index IDs to be consistent
    for i, q in enumerate(all_questions):
        q['id'] = f"ai-ml-{i+1}"
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(all_questions, f, indent=2)
    
    print(f"Consolidated {len(all_questions)} unique questions into {output_file}")

if __name__ == "__main__":
    consolidate()
