import base64
import urllib.request
import json
import os

mermaid_workflow = """graph TD
    A([Input: candidates.jsonl]) --> B(Parse JSON)
    B --> C{Is Honeypot?}
    C -->|Yes| D[Discard Candidate]
    C -->|No| E[Fetch Precomputed Embeddings]
    
    E --> F[Calculate Base Score]
    F -->|Semantic: Cosine Similarity| G[70% Weight]
    F -->|Lexical: Keyword Overlap| H[30% Weight]
    
    G --> I(Aggregate Base Score)
    H --> I
    
    I --> J[Apply Signal Multipliers]
    J -->|Experience, Location, Recency| K(Adjust Score)
    J -->|Notice Period, Response Rate| K
    
    K --> L(Sort Candidates Descending)
    L --> M(Select Top 100)
    M --> N[Generate Factual Reasonings]
    N --> O([Output: submission.csv])

    style A fill:#e1f5fe,stroke:#03a9f4,stroke-width:2px
    style O fill:#e8f5e9,stroke:#4caf50,stroke-width:2px
    style C fill:#fff3e0,stroke:#ff9800,stroke-width:2px
    style D fill:#ffebee,stroke:#f44336,stroke-width:2px
"""

mermaid_arch = """graph LR
    subgraph Data Input
        JD[Job Description / Target Profile]
        CAND[Candidate JSONL Files]
    end

    subgraph Offline Precomputation Layer
        EMB[sentence-transformers: all-MiniLM-L6-v2]
        NPZ[(candidate_embeddings.npz)]
        CAND -.-> EMB
        EMB -.-> NPZ
    end

    subgraph Runtime Inference Engine
        PARSE[JSON Parser]
        
        subgraph Validation Module
            HP[honeypot.py: Timeline Checks]
        end
        
        subgraph Scoring Module
            SEM[Semantic Scorer]
            LEX[Lexical Scorer]
            MULT[Heuristic Multipliers]
        end
        
        subgraph Output Module
            REAS[Reasoning Generator]
            CSV[CSV Writer]
        end
    end

    CAND --> PARSE
    PARSE --> HP
    HP -->|Valid Candidates| SEM
    HP -->|Valid Candidates| LEX
    NPZ --> SEM
    JD --> SEM
    
    SEM --> MULT
    LEX --> MULT
    
    MULT --> REAS
    REAS --> CSV
    CSV --> FINAL([submission.csv])

    style NPZ fill:#f3e5f5,stroke:#9c27b0,stroke-width:2px
    style HP fill:#fff3e0,stroke:#ff9800,stroke-width:2px
    style FINAL fill:#e8f5e9,stroke:#4caf50,stroke-width:2px
"""

def save_mermaid(mermaid_str, filename):
    try:
        encoded = base64.urlsafe_b64encode(mermaid_str.encode('utf-8')).decode('utf-8')
        url = f"https://mermaid.ink/img/{encoded}?type=png"
        print(f"Downloading {filename} from {url[:50]}...")
        
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as response, open(filename, 'wb') as out_file:
            data = response.read()
            out_file.write(data)
        print(f"Saved {filename}")
    except Exception as e:
        print(f"Error saving {filename}: {e}")

save_mermaid(mermaid_workflow, r"D:\Learning\Self_learning\Hack2Skills\India_Runs\workflow.png")
save_mermaid(mermaid_arch, r"D:\Learning\Self_learning\Hack2Skills\India_Runs\architecture.png")
