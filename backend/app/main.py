from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routers.processes import router as process_router

app = FastAPI(
    title="AI Pharmacy Process Transformation Designer",
    description="Enterprise AI application for transforming healthcare and pharmacy processes"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
    "http://localhost:5173",
    "https://ai-pharmacy-process-designer.vercel.app",
],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(process_router)


@app.get("/")
def root():
    return {
        "message": "AI Pharmacy Process Transformation Designer"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }