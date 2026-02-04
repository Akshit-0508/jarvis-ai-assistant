"""
Main FastAPI application for the Jarvis Personal AI Assistant
"""
from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

from llm_service import LLMService
from vector_store import VectorStore

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Jarvis AI Assistant",
    description="Personal AI Assistant with LLM and Vector Database",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
llm_service = LLMService()
vector_store = VectorStore()


# Pydantic models
class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[str] = None


class ChatResponse(BaseModel):
    response: str
    conversation_id: str
    sources: Optional[List[str]] = None


class DocumentRequest(BaseModel):
    content: str
    metadata: Optional[dict] = None


class HealthResponse(BaseModel):
    status: str
    llm_available: bool
    vector_db_available: bool


@app.get("/", response_model=dict)
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Jarvis AI Assistant API",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health", response_model=HealthResponse)
async def health_check():
    """Check the health of all services"""
    llm_available = llm_service.is_available()
    vector_db_available = vector_store.is_available()
    
    return HealthResponse(
        status="healthy" if (llm_available and vector_db_available) else "degraded",
        llm_available=llm_available,
        vector_db_available=vector_db_available
    )


@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Main chat endpoint - processes user queries with context from vector DB
    """
    try:
        # Retrieve relevant context from vector store
        relevant_docs = vector_store.search(request.message, top_k=3)
        
        # Build context for LLM
        context = "\n\n".join([doc["text"] for doc in relevant_docs])
        
        # Generate response using LLM
        response = llm_service.generate_response(
            query=request.message,
            context=context,
            conversation_id=request.conversation_id
        )
        
        # Extract source metadata
        sources = [doc.get("metadata", {}).get("source", "Unknown") 
                  for doc in relevant_docs]
        
        return ChatResponse(
            response=response["answer"],
            conversation_id=response["conversation_id"],
            sources=sources if sources else None
        )
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")


@app.post("/documents")
async def add_document(request: DocumentRequest):
    """
    Add a document to the knowledge base
    """
    try:
        doc_id = vector_store.add_document(
            text=request.content,
            metadata=request.metadata or {}
        )
        
        return {
            "status": "success",
            "document_id": doc_id,
            "message": "Document added to knowledge base"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error adding document: {str(e)}")


@app.post("/documents/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Upload a file to the knowledge base
    """
    try:
        # Read file content
        content = await file.read()
        text_content = content.decode('utf-8')
        
        # Add to vector store
        doc_id = vector_store.add_document(
            text=text_content,
            metadata={"source": file.filename, "type": "uploaded_file"}
        )
        
        return {
            "status": "success",
            "document_id": doc_id,
            "filename": file.filename,
            "message": "File uploaded and added to knowledge base"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error uploading file: {str(e)}")


@app.get("/documents")
async def list_documents():
    """
    List all documents in the knowledge base
    """
    try:
        stats = vector_store.get_stats()
        return {
            "status": "success",
            "stats": stats
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error listing documents: {str(e)}")


@app.delete("/documents/{document_id}")
async def delete_document(document_id: str):
    """
    Delete a document from the knowledge base
    """
    try:
        vector_store.delete_document(document_id)
        return {
            "status": "success",
            "message": f"Document {document_id} deleted"
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error deleting document: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    
    host = os.getenv("API_HOST", "0.0.0.0")
    port = int(os.getenv("API_PORT", 8000))
    
    print(f"🚀 Starting Jarvis AI Assistant API on {host}:{port}")
    print(f"📚 API Documentation: http://{host}:{port}/docs")
    
    uvicorn.run(app, host=host, port=port, reload=False)
