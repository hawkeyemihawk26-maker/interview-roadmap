import json
import html

file_path = r"c:\projects\roadmap\src\data\roadmap-data.json"

with open(file_path, 'r', encoding='utf-8') as f:
    data = json.load(f)

web3_domain = None
for domain in data:
    if domain.get('id') == 'web3':
        web3_domain = domain
        break

if not web3_domain:
    print("Web3 domain not found")
    exit(1)

vault = web3_domain.get('interviewVault', [])

html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Web3 Mermaid Diagrams Test</title>
    <script type="module">
        import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
        mermaid.initialize({ startOnLoad: true });
    </script>
    <style>
        body { font-family: sans-serif; padding: 20px; }
        .test-case { margin-bottom: 40px; border: 1px solid #ccc; padding: 20px; border-radius: 5px; }
        .title { font-weight: bold; margin-bottom: 10px; }
        .mermaid { background: #f9f9f9; }
    </style>
</head>
<body>
    <h1>Web3 Mermaid Diagrams Test</h1>
"""

for q in vault:
    q_id = q.get('id')
    diagram = q.get('diagram')
    if diagram:
        html_content += f"""
    <div class="test-case">
        <div class="title">Question ID: {q_id}</div>
        <pre class="mermaid">
{html.escape(diagram)}
        </pre>
    </div>
"""

html_content += """
</body>
</html>
"""

output_path = r"c:\projects\roadmap\scratch\test_render.html"
with open(output_path, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Generated {output_path}")
