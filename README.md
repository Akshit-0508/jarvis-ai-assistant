# Build Your Own Jarvis - Personal AI Assistant

A self-hosted personal AI assistant powered by Large Language Models (LLM) with vector database integration for contextual knowledge retrieval.

## Features

- 🤖 Self-hosted LLM integration (LLaMA via Ollama)
- 🧠 Vector database for knowledge storage and retrieval (Pinecone)
- 💬 Interactive chatbot UI
- 📚 Document embedding and semantic search
- 🔄 Real-time conversational interface

## Architecture

```
┌─────────────┐      ┌──────────────┐      ┌─────────────┐
│  Frontend   │─────▶│   Backend    │─────▶│   Pinecone  │
│  (Next.js)  │      │  (FastAPI)   │      │   Vector DB │
└─────────────┘      └──────────────┘      └─────────────┘
                            │
                            ▼
                     ┌──────────────┐
                     │  LLM Model   │
                     │  (Ollama)    │
                     └──────────────┘
```

## Prerequisites

- Python 3.9+
- Node.js 18+
- Ollama (for local LLM)
- Pinecone API key

## Quick Start

### 1. Install Ollama and Download LLaMA

```bash
# Install Ollama from https://ollama.ai
# Then pull a model (e.g., llama2)
ollama pull llama2
```

### 2. Set up Backend

```bash
cd backend
python -m venv venv
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
# source venv/bin/activate

pip install -r requirements.txt
cp .env.example .env
# Edit .env with your Pinecone API key
python main.py
```

### 3. Set up Frontend

```bash
cd frontend
npm install
npm run dev
```

### 4. Access the Application

- Frontend: http://localhost:3000
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Project Structure

```
.
├── backend/                # FastAPI backend
│   ├── main.py            # Main API server
│   ├── llm_service.py     # LLM integration
│   ├── vector_store.py    # Pinecone integration
│   ├── requirements.txt   # Python dependencies
│   └── .env.example       # Environment template
├── frontend/              # Next.js frontend
│   ├── src/
│   │   ├── app/          # App router
│   │   └── components/   # React components
│   └── package.json
└── README.md
```

## Usage

1. **Upload Knowledge**: Add documents through the UI to build your knowledge base
2. **Ask Questions**: Chat with your AI assistant using natural language
3. **Get Answers**: Receive contextually relevant responses based on your knowledge base

## Technologies

- **Backend**: Python, FastAPI, LangChain
- **Frontend**: Next.js, React, TypeScript, TailwindCSS
- **LLM**: Ollama (LLaMA 2)
- **Vector DB**: Pinecone
- **Embeddings**: sentence-transformers

## License

MIT
