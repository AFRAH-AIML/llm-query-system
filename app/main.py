from fastapi import FastAPI
from app.api.v1.endpoints import router as query_router

app = FastAPI(title="LLM-Powered Query–Retrieval System")
app.include_router(query_router, prefix="/api/v1")
