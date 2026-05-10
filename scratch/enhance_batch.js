const fs = require('fs');
const e = {
"ai-ml-91": `**Prompt Engineering** is the art and science of crafting inputs to LLMs that reliably produce desired outputs — it's the primary interface between humans and foundation models.

### Prompting Techniques

\`\`\`mermaid
graph TB
    PE[Prompt Engineering] --> B[Basic]
    PE --> A[Advanced]
    PE --> S[Structured]
    B --> ZS["Zero-shot<br/>'Translate this to French'"]
    B --> FS["Few-shot<br/>'Here are 3 examples...'"]
    A --> COT["Chain-of-Thought<br/>'Think step by step'"]
    A --> TOT["Tree-of-Thought<br/>Explore multiple paths"]
    A --> SC["Self-Consistency<br/>Sample N, vote"]
    S --> FMT["Format control<br/>JSON mode, schema"]
    S --> SYS["System prompts<br/>Role, constraints"]
    style COT fill:#10b981,color:#fff
    style FS fill:#6366f1,color:#fff
    style FMT fill:#f59e0b,color:#fff
\`\`\`

### Best Practices
| Technique | When to Use | Effect |
|-----------|------------|--------|
| Be specific | Always | Reduces ambiguity |
| Give examples | Complex formats | Demonstrates expected output |
| Set role/persona | Tone control | "You are a senior engineer..." |
| Constrain output | Parsing needed | "Respond in JSON only" |
| Chain-of-Thought | Reasoning tasks | Dramatically improves accuracy |
| Break into steps | Complex tasks | Reduces errors per step |

### Anti-Patterns
- Vague instructions ("make it better")
- Contradictory constraints
- Assuming context from previous conversations
- Not specifying output format`,

"ai-ml-92": `**AI Agents** are autonomous systems that use LLMs as reasoning engines, augmented with tools, memory, and planning capabilities to accomplish complex goals with minimal human intervention.

### Agent Architecture

\`\`\`mermaid
graph TB
    U["User Goal"] --> P["Planner<br/>(LLM reasoning)"]
    P --> A["Action Selection"]
    A --> T1["Tool: Search Web"]
    A --> T2["Tool: Execute Code"]
    A --> T3["Tool: Query Database"]
    A --> T4["Tool: Send Email"]
    T1 --> O["Observation<br/>(tool result)"]
    T2 --> O
    T3 --> O
    T4 --> O
    O --> M["Memory<br/>(context update)"]
    M --> P
    P -->|"Goal achieved"| R["Final Response"]
    style P fill:#6366f1,color:#fff
    style A fill:#f59e0b,color:#fff
    style M fill:#10b981,color:#fff
\`\`\`

### Agent Patterns
| Pattern | Description | Example |
|---------|-------------|---------|
| ReAct | Reason + Act iteratively | "Think: I need X → Act: Search X → Observe: ..." |
| Plan-and-Execute | Plan all steps first, then execute | Task decomposition → sequential execution |
| Multi-Agent | Multiple specialized agents collaborate | Researcher + Coder + Reviewer |
| Reflexion | Agent critiques and improves its own output | Self-evaluation loop |

### Key Frameworks (2026)
- **LangGraph**: Stateful agent graphs (LangChain)
- **CrewAI**: Multi-agent role-based teams
- **AutoGen**: Microsoft's multi-agent framework
- **OpenAI Agents SDK**: Function calling + code interpreter
- **Google ADK**: Agent Development Kit`,

"ai-ml-93": `**LangChain** is the most popular framework for building LLM-powered applications, providing abstractions for chains, agents, retrieval, memory, and tool use.

### Core Components

\`\`\`mermaid
graph TB
    LC[LangChain] --> M["Models<br/>LLM, Chat, Embeddings"]
    LC --> P["Prompts<br/>Templates, Few-shot"]
    LC --> C["Chains<br/>Sequential pipelines"]
    LC --> A["Agents<br/>Tool-using LLMs"]
    LC --> R["Retrieval<br/>RAG, Vector stores"]
    LC --> Mem["Memory<br/>Conversation, Buffer"]
    style M fill:#6366f1,color:#fff
    style C fill:#10b981,color:#fff
    style A fill:#f59e0b,color:#fff
    style R fill:#ef4444,color:#fff
\`\`\`

### LangChain vs LangGraph
| Feature | LangChain | LangGraph |
|---------|-----------|-----------|
| Paradigm | Sequential chains | Stateful graphs |
| Control flow | Linear, some branching | Full graph with cycles |
| State management | Limited | First-class (checkpointing) |
| Best for | Simple RAG, chains | Complex agents, workflows |
| Human-in-the-loop | Manual | Built-in interrupts |

### Example: RAG Chain
\`\`\`python
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS

# Simple RAG pipeline
retriever = FAISS.load_local("index").as_retriever()
chain = retriever | prompt_template | ChatOpenAI() | output_parser
result = chain.invoke("How does attention work?")
\`\`\`

### When NOT to Use LangChain
- Simple API calls (just use the SDK directly)
- Performance-critical paths (abstraction overhead)
- When you need full control over the LLM interaction`,

"ai-ml-94": `**Vector Databases** are specialized databases optimized for storing, indexing, and querying high-dimensional embedding vectors for similarity search — the backbone of RAG systems.

### How Vector Search Works

\`\`\`mermaid
graph LR
    Q["Query text"] --> E["Embedding<br/>Model"]
    E --> QV["Query Vector<br/>[0.2, 0.8, ...]"]
    QV --> S["Similarity<br/>Search (ANN)"]
    DB["Vector DB<br/>Millions of vectors"] --> S
    S --> R["Top-K most<br/>similar results"]
    style E fill:#6366f1,color:#fff
    style S fill:#10b981,color:#fff
    style R fill:#f59e0b,color:#fff
\`\`\`

### Vector DB Comparison (2026)
| Database | Type | Strengths | Scaling |
|----------|------|-----------|---------|
| Pinecone | Managed cloud | Easy, serverless | Excellent |
| Weaviate | Open source | Hybrid search, multi-modal | Good |
| Chroma | Lightweight | Developer-friendly, embedded | Small-medium |
| Milvus | Open source | High performance, GPU support | Excellent |
| pgvector | PostgreSQL extension | Use existing Postgres | Good |
| Qdrant | Open source | Rich filtering, Rust-based | Good |

### Similarity Metrics
- **Cosine**: Most common for text embeddings (direction matters, not magnitude)
- **Euclidean (L2)**: When absolute distance matters
- **Dot Product**: When vectors are normalized, equivalent to cosine

### ANN Algorithms
- **HNSW**: Best quality/speed tradeoff (used by most DBs)
- **IVF**: Good for very large datasets
- **Product Quantization**: Memory-efficient approximate search`,

"ai-ml-95": `**Transformer Scaling Laws** describe the predictable relationship between model performance and three key factors: model size (parameters), dataset size, and compute budget.

### Chinchilla Scaling Laws

\`\`\`mermaid
graph TB
    SL[Scaling Laws] --> K["Kaplan et al. (2020)"]
    SL --> C["Chinchilla (2022)"]
    K --> K1["Loss ∝ N^(-0.076)<br/>N = parameters"]
    K --> K2["Bigger models always better<br/>(for fixed compute)"]
    C --> C1["Optimal: tokens ≈ 20× parameters"]
    C --> C2["Both model AND data must scale"]
    style C fill:#10b981,color:#fff
    style K fill:#6366f1,color:#fff
\`\`\`

### The Chinchilla Rule
| Model | Params | Training Tokens | Chinchilla Optimal? |
|-------|--------|----------------|-------------------|
| GPT-3 | 175B | 300B | ❌ Undertrained |
| Chinchilla | 70B | 1.4T | ✅ Optimal |
| LLaMA 3 | 70B | 15T | ✅ Overtrained (for inference efficiency) |

### Modern Insight (2024-2026)
The original Chinchilla rule optimizes for **training compute**. But for **inference cost**, it's better to **overtrain** smaller models on more data — a 7B model trained on 15T tokens can match a 70B trained on 1T.

### Key Takeaways
1. Performance is smooth and predictable (power law)
2. There are no "emergent capabilities" jumps at the loss level
3. You can predict performance of a 100B model from 1B experiments
4. **Inference scaling** (more test-time compute) is the new frontier`,

"ai-ml-96": `**Multi-Modal AI** processes and generates multiple types of data — text, images, audio, video — in a unified model architecture.

### Multi-Modal Architecture

\`\`\`mermaid
graph TB
    subgraph "Input Encoders"
        TE["Text Encoder<br/>(Tokenizer)"]
        VE["Vision Encoder<br/>(ViT / SigLIP)"]
        AE["Audio Encoder<br/>(Whisper)"]
    end
    subgraph "Fusion"
        F["Shared Transformer<br/>Cross-attention or<br/>interleaved tokens"]
    end
    subgraph "Output"
        TG["Text Generation"]
        IG["Image Generation"]
        AG["Audio Generation"]
    end
    TE --> F
    VE --> F
    AE --> F
    F --> TG
    F --> IG
    F --> AG
    style F fill:#6366f1,color:#fff
\`\`\`

### Multi-Modal Models (2026)
| Model | Modalities | Key Capability |
|-------|-----------|---------------|
| GPT-4o | Text, Image, Audio, Video | Unified native multi-modal |
| Gemini 2.0 | Text, Image, Audio, Video, Code | Largest context window |
| Claude 3.5 | Text, Image | Best vision understanding |
| LLaVA | Text, Image | Open-source vision-language |
| Whisper | Audio → Text | Best open-source ASR |

### Fusion Approaches
- **Early fusion**: Combine modalities at input (GPT-4o)
- **Late fusion**: Separate encoders, merge at output
- **Cross-attention**: Each modality attends to others (Flamingo)
- **Interleaved tokens**: Mix all modality tokens in one sequence`,

"ai-ml-97": `**Tokenization** is the process of converting raw text into a sequence of discrete tokens (integers) that an LLM can process. It's the fundamental bridge between human text and model computation.

### Tokenization Methods

\`\`\`mermaid
graph TB
    T[Tokenization] --> W["Word-level<br/>'Hello world' → ['Hello', 'world']"]
    T --> C["Character-level<br/>'Hello' → ['H','e','l','l','o']"]
    T --> S["Subword (Modern)<br/>'unhappiness' → ['un','happiness']"]
    S --> BPE["BPE<br/>(GPT, LLaMA)"]
    S --> WP["WordPiece<br/>(BERT)"]
    S --> SP["SentencePiece<br/>(T5, Gemma)"]
    style S fill:#10b981,color:#fff
    style BPE fill:#6366f1,color:#fff
\`\`\`

### BPE (Byte-Pair Encoding) Algorithm
1. Start with individual bytes/characters as tokens
2. Count all adjacent token pairs in the corpus
3. Merge the most frequent pair into a new token
4. Repeat N times (N = desired vocab size - initial vocab)

### Vocab Size Comparison
| Model | Tokenizer | Vocab Size |
|-------|-----------|-----------|
| GPT-4 | tiktoken (BPE) | 100,277 |
| LLaMA 3 | SentencePiece (BPE) | 128,256 |
| BERT | WordPiece | 30,522 |
| Gemma 2 | SentencePiece | 256,000 |

### Why Tokenization Matters
- Determines **context window** in real terms (4K tokens ≈ 3K words)
- Affects **cost** (APIs charge per token)
- Impacts **multilingual performance** (English-centric tokenizers need more tokens for other languages)
- Wrong tokenization → model can't understand or generate correctly`,

"ai-ml-98": `**Diffusion Models** generate data (images, video, audio) by learning to reverse a gradual noising process — they add noise step by step, then learn to denoise to create new data.

### Forward & Reverse Process

\`\`\`mermaid
graph LR
    subgraph "Forward (Adding Noise)"
        X0["Clean Image x₀"] -->|"+noise"| X1["x₁"]
        X1 -->|"+noise"| X2["x₂"]
        X2 -->|"+noise"| XT["Pure Noise xₜ"]
    end
    subgraph "Reverse (Denoising = Generation)"
        XT2["Random Noise"] -->|"predict & remove noise"| XR2["x_{t-1}"]
        XR2 -->|"predict & remove noise"| XR1["x₁"]
        XR1 -->|"predict & remove noise"| XR0["Generated Image x₀"]
    end
    style X0 fill:#10b981,color:#fff
    style XT fill:#ef4444,color:#fff
    style XR0 fill:#6366f1,color:#fff
\`\`\`

### Key Architectures
| Model | Innovation | Used By |
|-------|-----------|---------|
| DDPM | Original diffusion formulation | Research |
| Stable Diffusion | Latent space diffusion (efficient) | Open source community |
| DALL-E 3 | Text-to-image with ChatGPT integration | OpenAI |
| Imagen 3 | High fidelity text-to-image | Google |
| Sora | Video generation via diffusion transformers | OpenAI |

### Diffusion vs GANs
| Feature | Diffusion | GANs |
|---------|-----------|------|
| Training stability | Very stable | Notoriously unstable |
| Mode coverage | Excellent (full distribution) | Mode collapse risk |
| Quality | State-of-the-art | Previously SOTA |
| Speed | Slow (many steps) | Fast (single forward pass) |
| Controllability | Excellent (guidance) | Limited |`,

"ai-ml-99": `**Constitutional AI (CAI)** is Anthropic's approach to aligning AI systems using a set of written principles (a "constitution") that the model uses to self-critique and improve its own outputs.

### CAI Training Pipeline

\`\`\`mermaid
graph TB
    subgraph "Stage 1: Supervised"
        P["Harmful prompt"] --> R["Initial response<br/>(may be harmful)"]
        R --> C["Self-critique<br/>using constitution"]
        C --> Rev["Revised response<br/>(aligned)"]
        Rev --> SFT["Fine-tune on<br/>revised responses"]
    end
    subgraph "Stage 2: RLAIF"
        R2["Two responses"] --> AI["AI evaluates which<br/>is more constitutional"]
        AI --> RM["Train reward model<br/>from AI preferences"]
        RM --> RL["RL training<br/>(like RLHF but AI feedback)"]
    end
    style C fill:#6366f1,color:#fff
    style AI fill:#10b981,color:#fff
    style RL fill:#f59e0b,color:#fff
\`\`\`

### CAI vs RLHF
| Feature | RLHF | CAI (RLAIF) |
|---------|------|-------------|
| Feedback source | Human annotators | AI + constitution |
| Scalability | Limited (expensive) | High (automated) |
| Transparency | Implicit values | Explicit principles |
| Consistency | Varies by annotator | Consistent (same rules) |

### Example Constitutional Principles
1. "Choose the response that is least likely to be harmful"
2. "Choose the response that is most helpful while being honest"
3. "Avoid responses that are discriminatory or biased"
4. "When uncertain, acknowledge limitations rather than guessing"`,

"ai-ml-100": `**The future of AI (2025-2030)** is defined by several converging trends: reasoning models, multi-modal agents, efficient architectures, and the democratization of AI capabilities.

### Key Trends

\`\`\`mermaid
graph TB
    F[Future of AI] --> R["Reasoning Models<br/>o1, o3, DeepSeek-R1"]
    F --> A["Autonomous Agents<br/>Computer use, tool use"]
    F --> E["Efficiency<br/>Smaller, faster models"]
    F --> M["Multi-modal<br/>Native vision+audio+text"]
    F --> S["Safety & Alignment<br/>Constitutional AI, interpretability"]
    F --> D["Democratization<br/>Open source, on-device"]
    style R fill:#6366f1,color:#fff
    style A fill:#10b981,color:#fff
    style E fill:#f59e0b,color:#fff
    style S fill:#ef4444,color:#fff
\`\`\`

### Predictions
| Trend | Near-term (2025) | Mid-term (2027-2030) |
|-------|-----------------|---------------------|
| Reasoning | Chain-of-thought, o3 | Verifiable step-by-step proofs |
| Agents | Tool use, code execution | Full autonomous task completion |
| Efficiency | 7B models match 70B from 2023 | On-device GPT-4-class models |
| Multi-modal | Vision + text standard | Unified all-modality models |
| Safety | RLHF + Constitutional AI | Formal verification of alignment |
| Open source | LLaMA, Mistral, Gemma | Open models match closed |

### Emerging Paradigms
- **Test-time compute scaling**: Spending more compute at inference (thinking longer) rather than training larger models
- **Synthetic data flywheel**: Models generating training data for next-generation models
- **World models**: AI systems that build internal models of how the world works
- **Neurosymbolic AI**: Combining neural networks with symbolic reasoning for verifiable outputs`
};
const data = JSON.parse(fs.readFileSync('./scratch/ai_ml_100.json', 'utf8'));
let c = 0;
data.forEach(q => { if (e[q.id]) { q.answer = e[q.id]; c++; } });
fs.writeFileSync('./scratch/ai_ml_100.json', JSON.stringify(data, null, 2));
console.log(`Enhanced ${c} questions (91-100)`);
