from sentence_transformers import SentenceTransformer
import numpy as np
from app.core.config import DEVICE

model = SentenceTransformer("all-MiniLM-L6-v2", device=DEVICE)

def get_similar_chunks(question, document_text, chunk_size=500):
    chunks = [document_text[i:i+chunk_size] for i in range(0, len(document_text), chunk_size)]
    chunk_embeddings = model.encode(chunks, convert_to_numpy=True, device=DEVICE)
    dim = chunk_embeddings.shape[1]

    try:
        import faiss
        if DEVICE == "cuda":
            res = faiss.StandardGpuResources()
            index = faiss.index_cpu_to_gpu(res, 0, faiss.IndexFlatL2(dim))
        else:
            index = faiss.IndexFlatL2(dim)
    except Exception:
        import faiss
        index = faiss.IndexFlatL2(dim)

    index.add(chunk_embeddings)
    q_embedding = model.encode([question], convert_to_numpy=True, device=DEVICE)
    _, I = index.search(q_embedding, k=3)
    return [chunks[i] for i in I[0]]