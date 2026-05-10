# Quick Reference Guide

## 🚀 Quick Start (5 Minutes)

```bash
# 1. Install Ollama
# Download from: https://ollama.ai/download

# 2. Pull llama3
ollama pull llama3

# 3. Install Python dependencies
cd backend
pip install -r requirements.txt

# 4. Start backend
python app.py

# 5. Open frontend
# Open frontend/index.html in your browser
```

## 📁 Project Structure

```
.
├── backend/
│   ├── app.py              # Flask API server
│   ├── rag_pipeline.py     # RAG orchestration with Ollama
│   ├── llm_config.py       # Ollama llama3 configuration
│   ├── pdf_loader.py       # PDF processing
│   ├── embeddings.py       # Text embeddings
│   ├── vector_store.py     # ChromaDB interface
│   └── requirements.txt    # Python dependencies
├── frontend/
│   └── index.html          # Web UI
├── data/                   # PDF storage
└── chroma_db/             # Vector database
```

## 🔧 Common Commands

### Ollama
```bash
ollama serve                    # Start Ollama server
ollama pull llama3             # Download llama3 model
ollama list                    # List installed models
ollama run llama3              # Test llama3 interactively
curl http://localhost:11434    # Check if Ollama is running
```

### Backend
```bash
cd backend
python app.py                  # Start Flask server
python test_integration.py     # Run integration tests
python quick_start.py          # Interactive setup
python llm_config.py           # Test Ollama connection
```

### API Testing
```bash
# Health check
curl http://localhost:5000/health

# Upload document
curl -X POST -F "file=@paper.pdf" http://localhost:5000/upload

# Query
curl -X POST http://localhost:5000/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the main contribution?"}'

# List documents
curl http://localhost:5000/documents

# System status
curl http://localhost:5000/status
```

## 🎯 API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/health` | Health check + system status |
| POST | `/upload` | Upload PDF document |
| POST | `/query` | Ask a question |
| GET | `/documents` | List uploaded documents |
| GET | `/status` | Detailed system status |

## ⚙️ Configuration Files

### `backend/llm_config.py`
```python
model_name = "llama3"           # LLM model
temperature = 0.7               # Creativity (0.0-1.0)
base_url = "http://localhost:11434"  # Ollama server
```

### `backend/rag_pipeline.py`
```python
top_k = 5                       # Chunks to retrieve
use_llm = True                  # Enable/disable LLM
```

### `backend/pdf_loader.py`
```python
chunk_size = 1000               # Characters per chunk
chunk_overlap = 200             # Overlap between chunks
```

## 🐛 Troubleshooting

### Problem: "LLM Available: ✗"
```bash
# Solution:
ollama serve                    # Start Ollama
ollama pull llama3             # Pull model
```

### Problem: Slow responses
```python
# In rag_pipeline.py:
top_k = 3                      # Reduce chunks

# In llm_config.py:
model_name = "mistral"         # Use faster model
```

### Problem: Poor answer quality
```python
# In rag_pipeline.py:
top_k = 7                      # More context

# In llm_config.py:
model_name = "llama3:70b"      # Better model
```

### Problem: Out of memory
```bash
# Use smaller model:
ollama pull phi3
```
```python
# In llm_config.py:
model_name = "phi3"
```

## 📊 Model Comparison

| Model | Size | RAM | Speed | Quality |
|-------|------|-----|-------|---------|
| phi3 | 3.8B | ~3GB | ⚡⚡⚡ | ⭐⭐ |
| mistral | 7B | ~5GB | ⚡⚡ | ⭐⭐⭐ |
| llama3 | 8B | ~8GB | ⚡⚡ | ⭐⭐⭐⭐ |
| llama3:70b | 70B | ~40GB | ⚡ | ⭐⭐⭐⭐⭐ |

## 💡 Usage Tips

### Better Questions
❌ "Tell me about this"  
✅ "What is the main contribution of this paper?"

❌ "Explain"  
✅ "Explain the methodology used in the experiments"

### Document Quality
✅ Text-based PDFs (best)  
⚠️ Scanned PDFs (may work)  
❌ Image-only PDFs (won't work)

### Performance
- First query: 10-20s (model loading)
- Subsequent queries: 3-10s
- Upload 10-page PDF: 2-3s
- Upload 50-page PDF: 8-12s

## 🔍 Status Indicators

### Backend Startup
```
✓ LLM Available: ✓              # Ollama working
✓ LLM Model: llama3             # Model loaded
✓ Documents: 3                  # PDFs uploaded
✓ Chunks: 45                    # Total chunks
```

### Query Response
```json
{
  "method": "llm_powered"       // Using Ollama
  "method": "fallback_retrieval" // No LLM, retrieval only
  "method": "no_documents"      // No PDFs uploaded
}
```

## 📚 Documentation Files

| File | Purpose |
|------|---------|
| `README.md` | Main documentation |
| `SETUP_OLLAMA.md` | Ollama installation guide |
| `USAGE_EXAMPLES.md` | Usage examples |
| `ARCHITECTURE.md` | System architecture |
| `INTEGRATION_SUMMARY.md` | Integration details |
| `CHECKLIST.md` | Setup checklist |
| `QUICK_REFERENCE.md` | This file |

## 🎓 Example Workflow

```bash
# 1. Start Ollama
ollama serve

# 2. Start backend (in new terminal)
cd backend
python app.py

# 3. Open frontend
# Open frontend/index.html in browser

# 4. Upload PDF
# Click "Choose PDF File" → Select paper.pdf → Upload

# 5. Ask questions
"What is the main contribution?"
"Explain the methodology"
"What are the results?"
```

## 🔗 Useful Links

- **Ollama**: https://ollama.ai/
- **Ollama Models**: https://ollama.ai/library
- **LangChain**: https://python.langchain.com/
- **ChromaDB**: https://docs.trychroma.com/
- **Sentence Transformers**: https://www.sbert.net/

## 🆘 Getting Help

1. Check `CHECKLIST.md` for setup issues
2. Run `python test_integration.py` to diagnose
3. Check `SETUP_OLLAMA.md` for Ollama issues
4. Review `USAGE_EXAMPLES.md` for usage patterns
5. Check Ollama GitHub: https://github.com/ollama/ollama/issues

## 🎯 Key Features

✅ Local LLM (no API keys needed)  
✅ Conversational answers (not just retrieval)  
✅ Source attribution  
✅ Fallback mode (works without LLM)  
✅ Modern dark UI  
✅ REST API  
✅ Production-ready code  

## ⚡ Performance Tuning

### For Speed
```python
# Use smaller model
model_name = "phi3"
# Reduce retrieval
top_k = 3
# Lower temperature
temperature = 0.3
```

### For Quality
```python
# Use larger model
model_name = "llama3:70b"
# More retrieval
top_k = 7
# Higher temperature
temperature = 0.8
```

### For Balance (Default)
```python
model_name = "llama3"
top_k = 5
temperature = 0.7
```

## 🎉 Success Checklist

- [ ] Ollama running
- [ ] llama3 model pulled
- [ ] Backend starts without errors
- [ ] Frontend loads correctly
- [ ] Can upload PDF
- [ ] Can query and get answers
- [ ] Sources are shown

**If all checked: You're ready to go! 🚀**
