import json
import os
import numpy as np
from sentence_transformers import SentenceTransformer
import torch
from tqdm import tqdm

def extract_candidate_text(cand):
    """
    Concatenates relevant professional text fields for embedding generation.
    """
    profile = cand.get("profile", {})
    headline = profile.get("headline", "")
    summary = profile.get("summary", "")
    
    # Extract skills
    skills = [s.get("name", "") for s in cand.get("skills", []) if s.get("name")]
    skills_text = ", ".join(skills)
    
    # Extract job history (only titles and companies to keep length short and encoding fast!)
    jobs = []
    for job in cand.get("career_history", []):
        title = job.get("title", "")
        company = job.get("company", "")
        jobs.append(f"{title} at {company}")
    jobs_text = "; ".join(jobs)
    
    # Combine everything
    text = f"{headline}. {summary}. Skills: {skills_text}. Experience: {jobs_text}."
    return text.strip()

def run_embedding_generation(candidates_file, output_npz_path, model_name='all-MiniLM-L6-v2', batch_size=256):
    print(f"Loading SentenceTransformer model: {model_name}...")
    device = 'cuda' if torch.cuda.is_available() else 'cpu'
    print(f"Using device: {device}")
    model = SentenceTransformer(model_name, device=device)
    
    print(f"Reading candidates from {candidates_file}...")
    candidate_ids = []
    candidate_texts = []
    
    with open(candidates_file, "r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue
            cand = json.loads(line)
            candidate_ids.append(cand["candidate_id"])
            candidate_texts.append(extract_candidate_text(cand))
            
    total = len(candidate_texts)
    print(f"Total candidates to embed: {total}")
    
    print("Generating embeddings (this may take a few minutes)...")
    embeddings = []
    
    # Process in batches with progress bar
    for i in tqdm(range(0, total, batch_size)):
        batch_texts = candidate_texts[i:i+batch_size]
        batch_embs = model.encode(batch_texts, show_progress_bar=False, convert_to_numpy=True)
        embeddings.append(batch_embs)
        
    embeddings = np.vstack(embeddings)
    
    # Precompute JD embedding
    jd_text = (
        "Senior AI Engineer, Founding Team. Deployed embeddings-based retrieval systems, "
        "sentence-transformers, dense retrieval, hybrid search, vector databases, Pinecone, "
        "Weaviate, Qdrant, Milvus, FAISS, Elasticsearch. Designing evaluation frameworks NDCG, "
        "MRR, MAP, offline-to-online evaluation. Strong Python coding. Deployed ML systems at product companies."
    )
    print("Precomputing target JD embedding...")
    jd_embedding = model.encode(jd_text, show_progress_bar=False, convert_to_numpy=True)
    
    print(f"Saving embeddings to {output_npz_path}...")
    np.savez_compressed(output_npz_path, ids=candidate_ids, embeddings=embeddings, jd_embedding=jd_embedding)
    print("Precomputation completed successfully!")

if __name__ == "__main__":
    base_dir = r"D:\Learning\Self_learning\Hack2Skills\India_Runs\[PUB] India_runs_data_and_ai_challenge\[PUB] India_runs_data_and_ai_challenge\India_runs_data_and_ai_challenge"
    candidates_file = os.path.join(base_dir, "candidates.jsonl")
    output_npz_path = os.path.join(os.path.dirname(__file__), "candidate_embeddings.npz")
    
    # Execute
    if os.path.exists(candidates_file):
        run_embedding_generation(candidates_file, output_npz_path)
    else:
        print(f"Candidates file not found at {candidates_file}")
