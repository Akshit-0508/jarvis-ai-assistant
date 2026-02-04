"""
Upload sample document to Jarvis knowledge base
"""
import requests
import time

# Wait for backend to be ready
print("Waiting for backend to start...")
time.sleep(10)

# Read the document
with open('sample_knowledge_base_document.txt', 'r', encoding='utf-8') as f:
    content = f.read()

# Upload to knowledge base
print("Uploading document to knowledge base...")
try:
    response = requests.post(
        'http://localhost:8000/documents',
        json={
            "content": content,
            "metadata": {
                "source": "sample_knowledge_base_document.txt",
                "category": "technical_documentation",
                "date": "2026-02-04",
                "type": "project_documentation"
            }
        },
        timeout=30
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"\n✅ Success!")
        print(f"Document ID: {data['document_id']}")
        print(f"Message: {data['message']}")
    else:
        print(f"\n❌ Error: {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"\n❌ Failed to upload: {e}")
    print("\nMake sure:")
    print("1. Backend is running: python backend/main.py")
    print("2. Pinecone API key is configured in backend/.env")
    print("3. You have internet connection for Pinecone")
