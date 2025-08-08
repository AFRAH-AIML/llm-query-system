from transformers import pipeline
from app.core.config import LLM_MODEL_NAME, DEVICE

qa_pipeline = pipeline("text-generation", model=LLM_MODEL_NAME, device=0 if DEVICE == "cuda" else -1)

def evaluate_logic(question, context_chunks):
    context = "\n".join(context_chunks)
    prompt = f"""[Context]\n{context}\n\n[Question]\n{question}\n\n[Answer] Provide a short and direct answer:"""
    result = qa_pipeline(prompt, max_new_tokens=200, do_sample=False)
    return result[0]['generated_text'].split("[Answer]")[-1].strip()