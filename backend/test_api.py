"""
Example usage and testing script for Jarvis AI Assistant
"""
import requests
import json

# API base URL
BASE_URL = "http://localhost:8000"


def check_health():
    """Check if the API is healthy"""
    print("🔍 Checking API health...")
    response = requests.get(f"{BASE_URL}/health")
    data = response.json()
    
    print(f"Status: {data['status']}")
    print(f"LLM Available: {data['llm_available']}")
    print(f"Vector DB Available: {data['vector_db_available']}")
    print()


def add_sample_documents():
    """Add sample documents to the knowledge base"""
    print("📚 Adding sample documents...")
    
    documents = [
        {
            "content": """
            Jarvis AI Assistant is a self-hosted personal AI assistant powered by LLaMA and Pinecone.
            It provides intelligent conversational responses based on your custom knowledge base.
            Key features include:
            - Natural language understanding
            - Vector-based semantic search
            - Document embedding and retrieval
            - Conversational context maintenance
            """,
            "metadata": {"source": "product_info", "type": "documentation"}
        },
        {
            "content": """
            Technical Stack:
            - Backend: Python, FastAPI, LangChain
            - Frontend: Next.js, React, TypeScript, TailwindCSS
            - LLM: Ollama (LLaMA 2)
            - Vector Database: Pinecone
            - Embeddings: sentence-transformers (all-MiniLM-L6-v2)
            """,
            "metadata": {"source": "tech_stack", "type": "technical"}
        },
        {
            "content": """
            Setup Requirements:
            1. Python 3.9 or higher
            2. Node.js 18 or higher
            3. Ollama installed locally
            4. Pinecone API key
            5. Active internet connection for Pinecone
            
            The system uses vector embeddings to find relevant context and feeds it to the LLM
            for generating contextually aware responses.
            """,
            "metadata": {"source": "requirements", "type": "documentation"}
        }
    ]
    
    for i, doc in enumerate(documents):
        response = requests.post(
            f"{BASE_URL}/documents",
            json=doc
        )
        
        if response.status_code == 200:
            data = response.json()
            print(f"✓ Document {i+1} added: {data['document_id']}")
        else:
            print(f"✗ Failed to add document {i+1}: {response.text}")
    
    print()


def ask_question(question: str):
    """Ask a question to Jarvis"""
    print(f"❓ Question: {question}")
    
    response = requests.post(
        f"{BASE_URL}/chat",
        json={"message": question}
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"🤖 Jarvis: {data['response']}")
        
        if data.get('sources'):
            print(f"📎 Sources: {', '.join(data['sources'])}")
    else:
        print(f"✗ Error: {response.text}")
    
    print("\n" + "="*80 + "\n")


def main():
    """Main function to test the API"""
    print("\n" + "="*80)
    print("Jarvis AI Assistant - API Test Script")
    print("="*80 + "\n")
    
    # Check health
    try:
        check_health()
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure the backend is running!")
        print("Run: python backend/main.py")
        return
    
    # Add sample documents
    print("Would you like to add sample documents? (y/n)")
    if input().lower() == 'y':
        add_sample_documents()
    
    # Interactive Q&A
    print("Ask questions to Jarvis (type 'exit' to quit):\n")
    
    sample_questions = [
        "What is Jarvis AI Assistant?",
        "What technologies does it use?",
        "What are the setup requirements?",
    ]
    
    print("Sample questions you can ask:")
    for i, q in enumerate(sample_questions, 1):
        print(f"{i}. {q}")
    print()
    
    while True:
        question = input("You: ").strip()
        
        if question.lower() in ['exit', 'quit', 'q']:
            print("Goodbye! 👋")
            break
        
        if not question:
            continue
        
        ask_question(question)


if __name__ == "__main__":
    main()
