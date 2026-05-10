const fs = require('fs');
const path = require('path');

const dataPath = path.join(__dirname, '..', 'src', 'data', 'roadmap-data.json');
const data = JSON.parse(fs.readFileSync(dataPath, 'utf8'));

const aiml = data.find(d => d.slug === 'ai-ml');

// Fix Q49 - Perplexity (index 48)
const q49 = aiml.interviewVault[48];
if (q49.id === 'ai-ml-49' && !q49.answer.includes('mermaid')) {
  q49.answer += `

### Perplexity Computation Flow

\`\`\`mermaid
graph LR
    A["Input Text<br/>Sequence"] --> B["Tokenize<br/>into N tokens"]
    B --> C["Model predicts<br/>P(token_i | context)"]
    C --> D["Compute log<br/>probabilities"]
    D --> E["Average:<br/>-1/N × Σ log P"]
    E --> F["Exponentiate:<br/>exp(avg)"]
    F --> G["Perplexity<br/>Score"]

    style A fill:#1e3a5f,stroke:#60a5fa,color:#e2e8f0
    style B fill:#1e3a5f,stroke:#60a5fa,color:#e2e8f0
    style C fill:#1e3a5f,stroke:#60a5fa,color:#e2e8f0
    style D fill:#1e3a5f,stroke:#60a5fa,color:#e2e8f0
    style E fill:#7c3aed,stroke:#a78bfa,color:#e2e8f0
    style F fill:#7c3aed,stroke:#a78bfa,color:#e2e8f0
    style G fill:#059669,stroke:#34d399,color:#e2e8f0
\`\`\`

### Interpreting Perplexity Scores

\`\`\`mermaid
graph TD
    subgraph Interpretation["Perplexity Scale"]
        LOW["PPL < 20<br/>✅ Excellent"]
        MED["PPL 20-50<br/>⚡ Good"]
        HIGH["PPL 50-100<br/>⚠️ Moderate"]
        BAD["PPL > 100<br/>❌ Poor"]
    end
    LOW --> U1["Model confidently<br/>predicts next tokens"]
    MED --> U2["Model performs<br/>reasonably well"]
    HIGH --> U3["Model struggles<br/>with some patterns"]
    BAD --> U4["Model is frequently<br/>surprised by text"]

    style LOW fill:#059669,stroke:#34d399,color:#e2e8f0
    style MED fill:#2563eb,stroke:#60a5fa,color:#e2e8f0
    style HIGH fill:#d97706,stroke:#fbbf24,color:#1e293b
    style BAD fill:#dc2626,stroke:#f87171,color:#e2e8f0
    style U1 fill:#0f172a,stroke:#334155,color:#94a3b8
    style U2 fill:#0f172a,stroke:#334155,color:#94a3b8
    style U3 fill:#0f172a,stroke:#334155,color:#94a3b8
    style U4 fill:#0f172a,stroke:#334155,color:#94a3b8
\`\`\``;
  console.log('✅ Fixed Q49 - Perplexity');
} else {
  console.log('⏭️ Q49 already has diagram or ID mismatch');
}

// Fix Q51 - ROUGE score (index 50)
const q51 = aiml.interviewVault[50];
if (q51.id === 'ai-ml-51' && !q51.answer.includes('mermaid')) {
  q51.answer += `

### ROUGE Evaluation Pipeline

\`\`\`mermaid
graph LR
    A["Reference<br/>Summary"] --> C["Token<br/>Extraction"]
    B["Generated<br/>Summary"] --> D["Token<br/>Extraction"]
    C --> E["Compute<br/>Overlap"]
    D --> E
    E --> F["ROUGE-1<br/>Unigrams"]
    E --> G["ROUGE-2<br/>Bigrams"]
    E --> H["ROUGE-L<br/>LCS"]
    F --> I["Precision<br/>Recall, F1"]
    G --> I
    H --> I

    style A fill:#059669,stroke:#34d399,color:#e2e8f0
    style B fill:#7c3aed,stroke:#a78bfa,color:#e2e8f0
    style C fill:#1e3a5f,stroke:#60a5fa,color:#e2e8f0
    style D fill:#1e3a5f,stroke:#60a5fa,color:#e2e8f0
    style E fill:#d97706,stroke:#fbbf24,color:#1e293b
    style F fill:#2563eb,stroke:#60a5fa,color:#e2e8f0
    style G fill:#2563eb,stroke:#60a5fa,color:#e2e8f0
    style H fill:#2563eb,stroke:#60a5fa,color:#e2e8f0
    style I fill:#059669,stroke:#34d399,color:#e2e8f0
\`\`\`

### ROUGE vs Other Metrics

\`\`\`mermaid
graph TD
    subgraph Metrics["Text Evaluation Metrics"]
        R["ROUGE<br/>Recall-focused"]
        BL["BLEU<br/>Precision-focused"]
        BS["BERTScore<br/>Semantic similarity"]
        ME["METEOR<br/>Harmonic mean"]
    end
    R --> R1["Best for:<br/>Summarization"]
    BL --> BL1["Best for:<br/>Translation"]
    BS --> BS1["Best for:<br/>Semantic tasks"]
    ME --> ME1["Best for:<br/>Balanced eval"]

    style R fill:#7c3aed,stroke:#a78bfa,color:#e2e8f0
    style BL fill:#2563eb,stroke:#60a5fa,color:#e2e8f0
    style BS fill:#059669,stroke:#34d399,color:#e2e8f0
    style ME fill:#d97706,stroke:#fbbf24,color:#1e293b
    style R1 fill:#0f172a,stroke:#334155,color:#94a3b8
    style BL1 fill:#0f172a,stroke:#334155,color:#94a3b8
    style BS1 fill:#0f172a,stroke:#334155,color:#94a3b8
    style ME1 fill:#0f172a,stroke:#334155,color:#94a3b8
\`\`\``;
  console.log('✅ Fixed Q51 - ROUGE score');
} else {
  console.log('⏭️ Q51 already has diagram or ID mismatch');
}

// Write back
fs.writeFileSync(dataPath, JSON.stringify(data, null, 2), 'utf8');
console.log('\n📝 roadmap-data.json updated successfully');
console.log('Total AI/ML questions: ' + aiml.interviewVault.length);
