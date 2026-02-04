# Getting Started with Jarvis AI Assistant

## Prerequisites Installation

### 1. Install Ollama (for LLaMA LLM)

**Windows:**
1. Download Ollama from: https://ollama.ai/download
2. Run the installer
3. Open PowerShell and verify installation:
   ```powershell
   ollama --version
   ```
4. Pull the LLaMA 2 model:
   ```powershell
   ollama pull llama2
   ```
   (This will download ~4GB, may take some time)

**Note:** You can also try smaller models like `ollama pull llama2:7b` or other models:
- `ollama pull mistral` - Mistral 7B (faster, smaller)
- `ollama pull codellama` - Code-focused model

### 2. Get Pinecone API Key

1. Go to: https://www.pinecone.io/
2. Sign up for a free account
3. Create a new project
4. Copy your API key from the dashboard
5. Note your environment (e.g., `us-west1-gcp`)

### 3. Install Python and Node.js

**Python 3.9+:**
- Download from: https://www.python.org/downloads/
- Make sure to check "Add Python to PATH" during installation

**Node.js 18+:**
- Download from: https://nodejs.org/
- Install the LTS version

## Setup Instructions

### Backend Setup

1. **Navigate to backend directory:**
   ```powershell
   cd d:\Diligent\backend
   ```

2. **Create and activate virtual environment:**
   ```powershell
   python -m venv venv
   .\venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**
   ```powershell
   # Copy the example env file
   copy .env.example .env
   
   # Edit .env with your favorite text editor
   notepad .env
   ```
   
   Update these values in `.env`:
   ```
   PINECONE_API_KEY=your_actual_api_key_here
   PINECONE_ENVIRONMENT=your_environment_here
   PINECONE_INDEX_NAME=jarvis-assistant
   ```

5. **Start the backend server:**
   ```powershell
   python main.py
   ```
   
   You should see:
   ```
   🚀 Starting Jarvis AI Assistant API on 0.0.0.0:8000
   📚 API Documentation: http://0.0.0.0:8000/docs
   ```

### Frontend Setup

1. **Open a new PowerShell window and navigate to frontend:**
   ```powershell
   cd d:\Diligent\frontend
   ```

2. **Install dependencies:**
   ```powershell
   npm install
   ```
   
   (This may take a few minutes)

3. **Start the development server:**
   ```powershell
   npm run dev
   ```
   
   You should see:
   ```
   ▲ Next.js 14.1.0
   - Local:        http://localhost:3000
   ```

### Access the Application

1. **Frontend UI:** http://localhost:3000
2. **Backend API:** http://localhost:8000
3. **API Documentation:** http://localhost:8000/docs

## Usage Guide

### 1. Build Your Knowledge Base

1. Click on the "📚 Knowledge Base" tab
2. Choose one of two options:
   - **Add Text Document:** Paste text directly
   - **Upload File:** Upload .txt, .md, .json, or .csv files

Example documents to try:
- Company information
- Product documentation
- FAQs
- Meeting notes
- Code documentation

### 2. Chat with Jarvis

1. Click on the "💬 Chat" tab
2. Type your questions in the input field
3. Jarvis will:
   - Search your knowledge base for relevant context
   - Use the LLaMA model to generate intelligent responses
   - Show source references when using your uploaded documents

### 3. Example Questions

Once you've uploaded some documents, try questions like:
- "What information do we have about [topic]?"
- "Summarize the main points from [document name]"
- "What are the key features of [product]?"

## Troubleshooting

### Backend Issues

**"LLM service not available"**
- Make sure Ollama is running: `ollama serve`
- Verify the model is downloaded: `ollama list`
- Check if you can access: http://localhost:11434

**"Vector store not available"**
- Verify your Pinecone API key in `.env`
- Check your internet connection
- Ensure you've created a Pinecone account

**"Module not found" errors**
- Activate your virtual environment: `.\venv\Scripts\activate`
- Reinstall dependencies: `pip install -r requirements.txt`

### Frontend Issues

**"Cannot connect to backend"**
- Ensure backend is running on port 8000
- Check `.env.local` has correct API URL

**"npm install" fails**
- Clear npm cache: `npm cache clean --force`
- Delete `node_modules` and `package-lock.json`, then retry

**Port already in use**
- Change port in package.json: `"dev": "next dev -p 3001"`

## Project Architecture

```
Backend (FastAPI):
├── main.py          - API endpoints
├── llm_service.py   - Ollama/LLaMA integration
└── vector_store.py  - Pinecone vector database

Frontend (Next.js):
├── app/page.tsx              - Main page
├── components/
│   ├── ChatInterface.tsx     - Chat UI
│   ├── DocumentUploader.tsx  - Upload UI
│   └── Header.tsx           - Header component
```

## Next Steps

1. **Customize the System Prompt:**
   Edit `llm_service.py` to change Jarvis's personality and behavior

2. **Add More Document Types:**
   Extend `vector_store.py` to support PDF, DOCX, etc.

3. **Improve Embeddings:**
   Try different sentence-transformer models for better semantic search

4. **Add Authentication:**
   Implement user authentication for multi-user support

5. **Deploy:**
   Deploy to cloud platforms (Vercel for frontend, AWS/GCP for backend)

## Additional Resources

- **Ollama Documentation:** https://github.com/ollama/ollama
- **Pinecone Documentation:** https://docs.pinecone.io/
- **FastAPI Documentation:** https://fastapi.tiangolo.com/
- **Next.js Documentation:** https://nextjs.org/docs

## Support

For issues or questions:
1. Check the troubleshooting section above
2. Review the API documentation at http://localhost:8000/docs
3. Check Ollama status: `ollama list` and `ollama serve`

Happy coding! 🚀
