"""
Vector Store Service using Pinecone for knowledge storage and retrieval
"""
import os
from typing import List, Dict, Optional
import uuid
from sentence_transformers import SentenceTransformer
try:
    from pinecone import Pinecone, ServerlessSpec
except ImportError:
    from pinecone import Pinecone
    from pinecone import ServerlessSpec


class VectorStore:
    """Service for managing vector database operations"""
    
    def __init__(self):
        self.api_key = os.getenv("PINECONE_API_KEY")
        self.index_name = os.getenv("PINECONE_INDEX_NAME", "jarvis-assistant")
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        self.dimension = 384  # Dimension for all-MiniLM-L6-v2
        
        # Initialize Pinecone
        self.pc = None
        self.index = None
        
        if self.api_key:
            try:
                self.pc = Pinecone(api_key=self.api_key)
                self._initialize_index()
            except Exception as e:
                print(f"Error initializing Pinecone: {e}")
    
    def _initialize_index(self):
        """Initialize or connect to Pinecone index"""
        try:
            # Check if index exists
            existing_indexes = self.pc.list_indexes().names()
            
            if self.index_name not in existing_indexes:
                # Create new index
                self.pc.create_index(
                    name=self.index_name,
                    dimension=self.dimension,
                    metric='cosine',
                    spec=ServerlessSpec(
                        cloud='aws',
                        region='us-east-1'
                    )
                )
                print(f"Created new Pinecone index: {self.index_name}")
            
            # Connect to index
            self.index = self.pc.Index(self.index_name)
            
        except Exception as e:
            print(f"Error initializing Pinecone index: {e}")
    
    def is_available(self) -> bool:
        """Check if vector store is available"""
        return self.index is not None
    
    def _generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for text"""
        embedding = self.embedding_model.encode(text)
        return embedding.tolist()
    
    def add_document(self, text: str, metadata: Optional[Dict] = None) -> str:
        """
        Add a document to the vector store
        
        Args:
            text: Document text
            metadata: Optional metadata dictionary
            
        Returns:
            Document ID
        """
        if not self.is_available():
            raise Exception("Vector store not available. Check Pinecone configuration.")
        
        # Generate unique ID
        doc_id = str(uuid.uuid4())
        
        # Generate embedding
        embedding = self._generate_embedding(text)
        
        # Prepare metadata
        full_metadata = metadata or {}
        full_metadata["text"] = text[:1000]  # Store first 1000 chars in metadata
        
        # Upsert to Pinecone
        self.index.upsert(
            vectors=[(doc_id, embedding, full_metadata)]
        )
        
        print(f"Added document {doc_id} to vector store")
        return doc_id
    
    def search(self, query: str, top_k: int = 3) -> List[Dict]:
        """
        Search for relevant documents
        
        Args:
            query: Search query
            top_k: Number of results to return
            
        Returns:
            List of relevant documents with metadata
        """
        if not self.is_available():
            print("Vector store not available, returning empty results")
            return []
        
        try:
            # Generate query embedding
            query_embedding = self._generate_embedding(query)
            
            # Search in Pinecone
            results = self.index.query(
                vector=query_embedding,
                top_k=top_k,
                include_metadata=True
            )
            
            # Format results
            documents = []
            for match in results.matches:
                documents.append({
                    "id": match.id,
                    "score": match.score,
                    "text": match.metadata.get("text", ""),
                    "metadata": match.metadata
                })
            
            return documents
            
        except Exception as e:
            print(f"Error searching vector store: {e}")
            return []
    
    def delete_document(self, doc_id: str):
        """Delete a document from the vector store"""
        if not self.is_available():
            raise Exception("Vector store not available")
        
        self.index.delete(ids=[doc_id])
        print(f"Deleted document {doc_id}")
    
    def get_stats(self) -> Dict:
        """Get statistics about the vector store"""
        if not self.is_available():
            return {"error": "Vector store not available"}
        
        try:
            stats = self.index.describe_index_stats()
            return {
                "total_vectors": stats.total_vector_count,
                "dimension": self.dimension,
                "index_name": self.index_name
            }
        except Exception as e:
            return {"error": str(e)}
