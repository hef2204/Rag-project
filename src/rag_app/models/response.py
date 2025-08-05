from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field


class RAGResponse(BaseModel):
    """Model for RAG-generated responses"""
    query: str = Field(..., description="Original user query")
    response: str = Field(..., description="Generated response")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Response confidence")
    sources: List[Dict[str, Any]] = Field(default_factory=list, description="Source documents used")
    processing_time: float = Field(..., ge=0.0, description="Processing time in seconds")
    model_used: str = Field(..., description="LLM model used for generation")
    tokens_used: Optional[int] = Field(None, description="Number of tokens used")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Response timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class SearchResult(BaseModel):
    """Model for search results"""
    content: str = Field(..., description="Search result content")
    document_id: int = Field(..., description="Source document ID")
    document_title: str = Field(..., description="Source document title")
    chunk_id: Optional[int] = Field(None, description="Source chunk ID")
    similarity_score: float = Field(..., ge=0.0, le=1.0, description="Similarity score")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")


class SearchResponse(BaseModel):
    """Model for search responses"""
    query: str = Field(..., description="Search query")
    results: List[SearchResult] = Field(..., description="Search results")
    total_count: int = Field(..., description="Total number of results")
    processing_time: float = Field(..., ge=0.0, description="Search processing time")
    model_used: str = Field(..., description="Embedding model used")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Search timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ErrorResponse(BaseModel):
    """Model for error responses"""
    error: str = Field(..., description="Error message")
    error_code: str = Field(..., description="Error code")
    details: Optional[Dict[str, Any]] = Field(None, description="Additional error details")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Error timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class ProcessingStatus(BaseModel):
    """Model for processing status updates"""
    task_id: str = Field(..., description="Processing task ID")
    status: str = Field(..., description="Processing status")
    progress: float = Field(..., ge=0.0, le=1.0, description="Processing progress (0-1)")
    message: str = Field(..., description="Status message")
    created_at: datetime = Field(default_factory=datetime.utcnow, description="Status timestamp")
    
    class Config:
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }
