from transformers import pipeline
from app.core.config import LLM_MODEL_NAME, DEVICE

def load_qa_pipeline():
    return pipeline("text-generation", model=LLM_MODEL_NAME, device=0 if DEVICE == "cuda" else -1)
