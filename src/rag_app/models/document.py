from datetime import datetime
from logging import ERROR
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field
from enum import Enum


class DocumentStatus(str, Enum):
    """
    Represents the status of a document in the RAG system.
    """
    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    UPLOADED = "uploaded"
    ANALYZED = "analyzed"
    ERROR = "error"


class DocumentType(str, Enum):
    """
    Represents the type of a document in the RAG system.
    """
    PDF = "pdf"
    DOCX = "docx"
    TXT = "txt"
    CSV = "csv"
    MP3 = "mp3"
    MP4 = "mp4"
    LOOM = "loom"
    IMAGE = "PNG"


class DocumentBase(BaseModel):
    """Base document model"""
    filename: str = Field(..., description="Original filename")
    file_type: DocumentType = Field(..., description="Document type")
    file_size: int = Field(..., ge=0, description="File size in bytes")
    title: Optional[str] = Field(None, max_length=200, description="Document title")
    description: Optional[str] = Field(None, max_length=1000, description="Document description")
    metadata: Dict[str, Any] = Field(default_factory=dict, description="Additional metadata")
    user_id: Optional[str] = Field(None, description="User who uploaded the document")

class Document(DocumentBase):
    """Complete document model with database fields"""
    id: int = Field(..., description="Document ID")
    file_path: str = Field(..., description="Path to stored file")
    status: DocumentStatus = Field(..., description="Processing status")
    created_at: datetime = Field(..., description="Upload timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    chunk_count: int = Field(default=0, description="Number of text chunks")
    embedding_count: int = Field(default=0, description="Number of embeddings generated")
    
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat()
        }


class DocumentChunk(BaseModel):
    id: int = Field(..., description="Chunk Id")

class DocumentResponse(BaseModel):
    """
    Represents a response for a document in the RAG system.
    """
    id: str = Field(..., description="The unique identifier for the document")
    name: str = Field(..., description="The name of the document")
    timestamp: datetime = Field(..., description="The timestamp of the document")
    status: DocumentStatus = Field(..., description="The status of the document")
    comments: str = Field(..., description="The comments of the document")



class CreateNewDocument(BaseModel):
    """ Model to create a new document in the RAG system."""
    pass

