"""
Production FastAPI Application: Agentic Blog Generation & Translation
======================================================================
Provides RESTful endpoints exposing LangGraph StateGraphs:
  POST /api/v1/generate-blog
  POST /api/v1/translate-blog
  GET  /health
"""

import uvicorn
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional

from blog_graph import build_blog_graph
from translation_graph import build_translation_graph

app = FastAPI(
    title="LangGraph Production Blog & Translation API",
    description="Enterprise REST API orchestrating multi-stage blog writing and multi-language translation StateGraphs.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request / Response Schemas
class BlogGenerationRequest(BaseModel):
    topic: str = Field(..., example="LangGraph Multi-Agent Architecture")
    target_audience: str = Field(default="Senior Software Engineers", example="AI Engineers")
    word_count_target: int = Field(default=1200, example=1500)

class BlogGenerationResponse(BaseModel):
    status: str
    topic: str
    outline: List[str]
    quality_score: int
    final_blog_post: str
    pipeline_logs: List[str]

class TranslationRequest(BaseModel):
    source_text: str = Field(..., example="# Introduction to LangGraph...")
    target_language: str = Field(default="Spanish", example="Spanish")

class TranslationResponse(BaseModel):
    status: str
    target_language: str
    translated_content: str
    translation_logs: List[str]

# Health Check
@app.get("/health", tags=["System"])
def health_check():
    return {"status": "healthy", "service": "LangGraph Blog Generation API", "version": "1.0.0"}

# Blog Generation Endpoint
@app.post("/api/v1/generate-blog", response_model=BlogGenerationResponse, tags=["Blog Pipeline"])
def generate_blog(request: BlogGenerationRequest):
    try:
        graph = build_blog_graph()
        initial_state = {
            "topic": request.topic,
            "target_audience": request.target_audience,
            "word_count_target": request.word_count_target,
            "outline": [],
            "draft": "",
            "critique": "",
            "quality_score": 0,
            "final_blog_post": "",
            "pipeline_logs": []
        }
        result = graph.invoke(initial_state)
        return BlogGenerationResponse(
            status="SUCCESS",
            topic=result["topic"],
            outline=result["outline"],
            quality_score=result["quality_score"],
            final_blog_post=result["final_blog_post"],
            pipeline_logs=result["pipeline_logs"]
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

# Translation Endpoint
@app.post("/api/v1/translate-blog", response_model=TranslationResponse, tags=["Translation Pipeline"])
def translate_blog(request: TranslationRequest):
    try:
        graph = build_translation_graph()
        initial_state = {
            "source_text": request.source_text,
            "target_language": request.target_language,
            "translated_text": "",
            "localized_text": "",
            "translation_logs": []
        }
        result = graph.invoke(initial_state)
        return TranslationResponse(
            status="SUCCESS",
            target_language=result["target_language"],
            translated_content=result["localized_text"],
            translation_logs=result["translation_logs"]
        )
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
