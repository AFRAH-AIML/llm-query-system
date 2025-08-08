from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from app.services.document_processor import process_document
from app.services.llm_parser import extract_queries
from app.services.embedding_search import get_similar_chunks
from app.services.clause_matcher import match_clauses
from app.services.logic_evaluator import evaluate_logic

router = APIRouter()

class QueryRequest(BaseModel):
    documents: str
    questions: list[str]

@router.post("/hackrx/run")
async def run_query(request: QueryRequest):
    try:
        doc_text = process_document(request.documents)
        structured_queries = extract_queries(request.questions)
        results = []

        for question in structured_queries:
            chunks = get_similar_chunks(question, doc_text)
            matched_clauses = match_clauses(question, chunks)
            final_answer = evaluate_logic(question, matched_clauses)
            results.append(final_answer)

        return {"answers": results}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))