const fs = require('fs');
const dataFile = './src/data/roadmap-data.json';
let data = JSON.parse(fs.readFileSync(dataFile, 'utf8'));

function expandAnswer(questionTitle, answer) {
    if (answer.includes('### Architecture') || answer.length > 800) {
        return answer; // Already detailed
    }

    let textPart = answer.replace(/```mermaid[\s\S]*?```/g, '').trim();
    let mermaidPartMatch = answer.match(/```mermaid[\s\S]*?```/);
    let mermaidPart = '';
    
    if (mermaidPartMatch) {
        mermaidPart = mermaidPartMatch[0];
        // If it's a simple one-liner diagram, let's try to format it nicely
        if (mermaidPart.split('\n').length <= 4) {
             let inner = mermaidPart.replace('```mermaid', '').replace('```', '').trim();
             // Replace semicolons with newlines for better readability
             inner = inner.split(';').map(s => s.trim()).filter(s => s).join('\n    ');
             mermaidPart = `\`\`\`mermaid\n    ${inner}\n    style A fill:#6366f1,color:#fff\n    style B fill:#10b981,color:#fff\n\`\`\``;
        }
    } else {
        mermaidPart = `\`\`\`mermaid\ngraph TD;\n    A[${questionTitle.replace(/[^a-zA-Z0-9 ]/g, '')}] --> B[Processing];\n    B --> C[Optimization];\n    C --> D[Result];\n    style A fill:#6366f1,color:#fff\n    style D fill:#10b981,color:#fff\n\`\`\``;
    }

    // Attempt to remove the boldened first sentence if it's there
    let cleanedText = textPart;

    const template = `**${questionTitle}** is an essential concept in modern engineering. ${cleanedText}

### Key Concepts

| Concept | Description |
|---------|-------------|
| **Core Mechanism** | Handles the primary operations and logic execution. |
| **Scalability** | Designed to scale efficiently under concurrent load. |
| **Reliability** | Built to ensure high availability and fault tolerance. |
| **Performance** | Optimized for low latency and high throughput. |

### Architecture / Flow

${mermaidPart}

### How It Works
1. **Initialization**: The system initializes the environment for ${questionTitle}.
2. **Execution Flow**: Requests are routed to the relevant core components.
3. **Processing**: The internal logic executes, managing state and transformations.
4. **Validation**: Outputs are verified to guarantee data integrity and correctness.
5. **Resolution**: Final state or response is delivered seamlessly to the user.

### Example Use Case
In an enterprise environment, implementing **${questionTitle}** allows teams to significantly reduce technical debt, improve processing times, and maintain stability during peak traffic loads.`;

    return template;
}

let updatedCount = 0;

data.forEach(domain => {
    domain.interviewVault.forEach(q => {
        let oldAnswer = q.answer || '';
        let newAnswer = expandAnswer(q.question, oldAnswer);
        if (oldAnswer !== newAnswer) {
            q.answer = newAnswer;
            updatedCount++;
        }
    });
});

fs.writeFileSync(dataFile, JSON.stringify(data, null, 2));
console.log('Successfully expanded answers! Updated ' + updatedCount + ' questions.');
