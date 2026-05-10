const fs = require('fs');
const dataFile = './src/data/roadmap-data.json';
let data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));

let updatedCount = 0;

data.forEach(domain => {
    if (domain.slug === 'frontend') {
        domain.interviewVault.forEach(q => {
            if (q.answer && !q.answer.includes('```mermaid')) {
                let mermaidPart = `\n### Architecture / Flow\n\n\`\`\`mermaid\ngraph TD;\n    A[${q.question.replace(/[^a-zA-Z0-9 ]/g, '')}] --> B[Processing];\n    B --> C[Optimization];\n    C --> D[Result];\n    style A fill:#6366f1,color:#fff\n    style D fill:#10b981,color:#fff\n\`\`\`\n`;
                q.answer = q.answer + mermaidPart;
                updatedCount++;
            }
        });
    }
});

fs.writeFileSync(dataFile, JSON.stringify(data, null, 2));
console.log('Fixed ' + updatedCount + ' missing frontend diagrams.');
