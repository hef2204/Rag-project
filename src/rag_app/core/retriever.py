from typing import List, Dict, Any, Optional
import numpy as np
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

from src.config.settings import settings
from src.rag_app.models.document import DocumentSearchQuery, SearchResult


class DocumentRetriever:
    """Handles document retrieval using semantic search"""
    
    def __init__(self):
        self.embedding_model = SentenceTransformer(settings.embedding_model)
        self.chroma_client = chromadb.Client(Settings(
            chroma_api_impl="rest",
            chroma_server_host=settings.chromadb_host,
            chroma_server_http_port=settings.chromadb_port
        ))
        self.collection = self._get_or_create_collection()
    
    def _get_or_create_collection(self):
        """Get or create the document collection"""
        try:
            collection = self.chroma_client.get_collection(
                name=settings.chromadb_collection_name
            )
        except:
            collection = self.chroma_client.create_collection(
                name=settings.chromadb_collection_name,
                metadata={"description": "Document embeddings for RAG system"}
            )
        return collection
    
    def generate_embeddings(self, texts: List[str]) -> np.ndarray:
        """Generate embeddings for a list of texts"""
        try:
            embeddings = self.embedding_model.encode(texts, convert_to_numpy=True)
            return embeddings
        except Exception as e:
            raise Exception(f"Failed to generate embeddings: {str(e)}")
    
    def add_documents(self, documents: List[Dict[str, Any]]) -> bool:
        """Add documents to the vector store"""
        try:
            if not documents:
                return True
            
            # Extract texts and metadata
            texts = [doc["content"] for doc in documents]
            metadatas = [doc["metadata"] for doc in documents]
            ids = [str(doc["id"]) for doc in documents]
            
            # Generate embeddings
            embeddings = self.generate_embeddings(texts)
            
            # Add to collection
            self.collection.add(
                embeddings=embeddings.tolist(),
                documents=texts,
                metadatas=metadatas,
                ids=ids
            )
            
            return True
        except Exception as e:
            raise Exception(f"Failed to add documents: {str(e)}")
    
    def search_documents(self, query: DocumentSearchQuery) -> List[SearchResult]:
        """Search for relevant documents"""
        try:
            # Generate query embedding
            query_embedding = self.generate_embeddings([query.query])
            
            # Search in collection
            results = self.collection.query(
                query_embeddings=query_embedding.tolist(),
                n_results=query.limit,
                where=self._build_search_filter(query)
            )
            
            # Convert to SearchResult objects
            search_results = []
            if results["documents"] and results["documents"][0]:
                for i, (doc, metadata, distance) in enumerate(zip(
                    results["documents"][0],
                    results["metadatas"][0],
                    results["distances"][0]
                )):
                    # Convert distance to similarity score (1 - distance)
                    similarity_score = 1 - distance
                    
                    search_results.append(SearchResult(
                        content=doc,
                        document_id=metadata.get("document_id", 0),
                        document_title=metadata.get("title", "Unknown"),
                        chunk_id=metadata.get("chunk_id"),
                        similarity_score=similarity_score,
                        metadata=metadata
                    ))
            
            return search_results
        except Exception as e:
            raise Exception(f"Failed to search documents: {str(e)}")
    
    def _build_search_filter(self, query: DocumentSearchQuery) -> Dict[str, Any]:
        """Build search filter based on query parameters"""
        filter_dict = {}
        
        if query.file_types:
            filter_dict["file_type"] = {"$in": query.file_types}
        
        if query.tags:
            filter_dict["tags"] = {"$in": query.tags}
        
        if query.status:
            filter_dict["status"] = query.status
        
        return filter_dict
    
    def delete_document(self, document_id: int) -> bool:
        """Delete a document from the vector store"""
        try:
            # Find and delete all chunks for this document
            results = self.collection.get(
                where={"document_id": document_id}
            )
            
            if results["ids"]:
                self.collection.delete(ids=results["ids"])
            
            return True
        except Exception as e:
            raise Exception(f"Failed to delete document: {str(e)}")
    
    def get_collection_stats(self) -> Dict[str, Any]:
        """Get collection statistics"""
        try:
            count = self.collection.count()
            return {
                "total_documents": count,
                "embedding_model": settings.embedding_model,
                "collection_name": settings.chromadb_collection_name
            }
        except Exception as e:
            raise Exception(f"Failed to get collection stats: {str(e)}")
    
    def clear_collection(self) -> bool:
        """Clear all documents from the collection"""
        try:
            self.collection.delete(where={})
            return True
        except Exception as e:
            raise Exception(f"Failed to clear collection: {str(e)}")
