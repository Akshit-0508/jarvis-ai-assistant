"""
LLM Service for interacting with Ollama (LLaMA)
"""
import os
from typing import Dict, Optional
import uuid
import ollama


class LLMService:
    """Service for managing LLM interactions"""
    
    def __init__(self):
        self.model = os.getenv("OLLAMA_MODEL", "llama2")
        self.base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
        self.conversations = {}  # Store conversation history
        
    def is_available(self) -> bool:
        """Check if Ollama service is available"""
        try:
            ollama.list()
            return True
        except Exception as e:
            print(f"LLM service not available: {e}")
            return False
    
    def generate_response(
        self,
        query: str,
        context: str = "",
        conversation_id: Optional[str] = None
    ) -> Dict[str, str]:
        """
        Generate a response using the LLM
        
        Args:
            query: User's question
            context: Relevant context from vector database
            conversation_id: Optional conversation ID for maintaining history
            
        Returns:
            Dictionary with answer and conversation_id
        """
        # Create or retrieve conversation ID
        if not conversation_id:
            conversation_id = str(uuid.uuid4())
        
        # Get conversation history
        history = self.conversations.get(conversation_id, [])
        
        # Build prompt with context
        system_prompt = """You are Jarvis, an intelligent personal AI assistant. 
You help users by answering their questions based on the provided context and your knowledge.
Be helpful, accurate, and concise. If you're not sure about something, say so.
"""
        
        # Construct the full prompt
        if context:
            prompt = f"""Context information is below:
---------------------
{context}
---------------------

Using the context above and your knowledge, please answer the following question:
{query}

If the context doesn't contain relevant information, use your general knowledge but mention that you're doing so.
"""
        else:
            prompt = f"""Please answer the following question:
{query}
"""
        
        try:
            # Generate response using Ollama
            messages = [
                {"role": "system", "content": system_prompt},
                *history,
                {"role": "user", "content": prompt}
            ]
            
            response = ollama.chat(
                model=self.model,
                messages=messages
            )
            
            answer = response['message']['content']
            
            # Update conversation history
            history.append({"role": "user", "content": query})
            history.append({"role": "assistant", "content": answer})
            
            # Keep only last 10 exchanges (20 messages)
            if len(history) > 20:
                history = history[-20:]
            
            self.conversations[conversation_id] = history
            
            return {
                "answer": answer,
                "conversation_id": conversation_id
            }
            
        except Exception as e:
            print(f"Error generating response: {e}")
            return {
                "answer": f"I apologize, but I encountered an error while processing your request. Please make sure Ollama is running and the {self.model} model is available.",
                "conversation_id": conversation_id
            }
    
    def clear_conversation(self, conversation_id: str):
        """Clear conversation history"""
        if conversation_id in self.conversations:
            del self.conversations[conversation_id]
