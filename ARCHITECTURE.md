# System Architecture

## 🏗️ High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                         Frontend                             │
│                     (index.html)                             │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────────────┐  │
│  │  Upload  │  │  Query   │  │  Response Display        │  │
│  │  Button  │  │  Input   │  │  (Answer + Sources)      │  │
│  └──────────┘  └──────────┘  └──────────────────────────┘  │
└────────────────────────┬────────────────────────────────────┘
                         │ HTTP REST API
                         │
┌────────────────────────▼────────────────────────────────────┐
│                    Flask Backend                             │
│                      (app.py)                                │
│  ┌──────────────────────────────────────────────────────┐  │
│  │  API Endpoints                                        │  │
│  │  • POST /upload    • POST /query                     │  │
│  │  • GET  /health    • GET  /documents                 │  │
│  │  • GET  /status                                       │  │
│  └──────────────────────┬───────────────────────────────┘  │
└─────────────────────────┼──────────────────────────────────┘
                          │
┌─────────────────────────▼──────────────────────────────────┐
│                   RAG Pipeline                              │
│                 (rag_pipeline.py)                           │
│  ┌──────────────────────────────────────────────────────┐ │
│  │  Orchestration Layer                                  │ │
│  │  • Document ingestion                                 │ │
│  │  • Query processing                                   │ │
│  │  • LLM integration                                    │ │
│  │  • Fallback handling                                  │ │
│  └──────────────────────┬───────────────────────────────┘ │
└─────────────────────────┼──────────────────────────────────┘
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
┌──────────────┐  ┌──────────────┐  ┌──────────────┐
│ PDF Loader   │  │  Embeddings  │  │  LLM Config  │
│              │  │              │  │              │
│ • Extract    │  │ • Sentence   │  │ • Ollama     │
│   text       │  │   Transform  │  │   llama3     │
│ • Chunk      │  │ • Generate   │  │ • Prompts    │
│   documents  │  │   vectors    │  │ • Config     │
└──────────────┘  └──────┬───────┘  └──────┬───────┘
                         │                 │
                         ▼                 ▼
                  ┌──────────────┐  ┌──────────────┐
                  │ Vector Store │  │   Ollama     │
                  │  (ChromaDB)  │  │   Server     │
                  │              │  │              │
                  │ • Store      │  │ • llama3     │
                  │   embeddings │  │   model      │
                  │ • Similarity │  │ • Generate   │
                  │   search     │  │   answers    │
                  └──────────────┘  └──────────────┘
```

## 🔄 Data Flow

### Document Upload Flow

```
1. User selects PDF
   │
   ▼
2. Frontend sends to /upload
   │
   ▼
3. Flask saves PDF to data/
   │
   ▼
4. PDFLoader extracts text
   │
   ▼
5. Text split into chunks (1000 chars)
   │
   ▼
6. EmbeddingModel generates vectors
   │
   ▼
7. VectorStore saves to ChromaDB
   │
   ▼
8. Response: "23 chunks processed"
```

### Query Flow (with LLM)

```
1. User asks question
   │
   ▼
2. Frontend sends to /query
   │
   ▼
3. RAGPipeline receives question
   │
   ▼
4. EmbeddingModel embeds question
   │
   ▼
5. VectorStore similarity search
   │
   ▼
6. Retrieve top-5 relevant chunks
   │
   ▼
7. CustomRetriever formats for LangChain
   │
   ▼
8. RetrievalQA builds context
   │
   ▼
9. Apply prompt template
   │
   ▼
10. Ollama llama3 generates answer
    │
    ▼
11. Extract sources from chunks
    │
    ▼
12. Return answer + sources
```

### Query Flow (without LLM - Fallback)

```
1. User asks question
   │
   ▼
2. Frontend sends to /query
   │
   ▼
3. RAGPipeline detects no LLM
   │
   ▼
4. VectorStore similarity search
   │
   ▼
5. Retrieve top-5 relevant chunks
   │
   ▼
6. Format chunks as context
   │
   ▼
7. Return context + sources
```

## 📦 Component Details

### 1. Frontend (index.html)

**Technology:** HTML, CSS, JavaScript  
**Purpose:** User interface for document upload and querying

**Key Features:**
- Dark modern UI with glassmorphism
- File upload with drag-and-drop
- Real-time status messages
- Response display with sources
- Mobile responsive

### 2. Flask API (app.py)

**Technology:** Flask, Flask-CORS  
**Purpose:** REST API server

**Endpoints:**
- `GET /health` - Health check with system status
- `POST /upload` - Upload and process PDFs
- `POST /query` - Process user questions
- `GET /documents` - List uploaded documents
- `GET /status` - Detailed system status

### 3. RAG Pipeline (rag_pipeline.py)

**Technology:** LangChain, Custom orchestration  
**Purpose:** Core RAG logic

**Components:**
- Document ingestion pipeline
- Query processing engine
- LangChain RetrievalQA integration
- Custom retriever for ChromaDB
- Fallback mechanism
- Source tracking

### 4. PDF Loader (pdf_loader.py)

**Technology:** PyPDF2, LangChain TextSplitter  
**Purpose:** PDF processing

**Features:**
- Text extraction from PDFs
- Recursive character splitting
- Configurable chunk size/overlap
- Metadata preservation

### 5. Embeddings (embeddings.py)

**Technology:** Sentence Transformers  
**Purpose:** Text vectorization

**Model:** `all-MiniLM-L6-v2` (384 dimensions)  
**Features:**
- Fast embedding generation
- Batch processing support
- Fallback to random embeddings

### 6. Vector Store (vector_store.py)

**Technology:** ChromaDB  
**Purpose:** Vector database

**Features:**
- Persistent storage
- Similarity search
- Metadata filtering
- Collection management

### 7. LLM Config (llm_config.py)

**Technology:** Ollama, LangChain  
**Purpose:** LLM management

**Features:**
- Ollama connection management
- Prompt templates
- Model configuration
- Connection testing

### 8. Ollama Server

**Technology:** Ollama  
**Purpose:** Local LLM inference

**Model:** llama3 (8B parameters)  
**Features:**
- Local inference (no API keys)
- Fast response times
- Multiple model support

## 🔐 Security Architecture

```
┌─────────────────────────────────────────┐
│  Security Layers                         │
├─────────────────────────────────────────┤
│  1. Local-only processing                │
│     • No external API calls              │
│     • Data stays on machine              │
│                                          │
│  2. CORS protection                      │
│     • Flask-CORS configured              │
│     • Origin validation                  │
│                                          │
│  3. Input validation                     │
│     • File type checking (.pdf only)     │
│     • Request validation                 │
│                                          │
│  4. Error handling                       │
│     • Graceful degradation               │
│     • No sensitive info in errors        │
└─────────────────────────────────────────┘
```

## 📊 Data Storage

```
Project Root
│
├── data/                    # PDF Storage
│   ├── paper1.pdf          # Original PDFs
│   ├── paper2.pdf
│   └── ...
│
├── chroma_db/              # Vector Database
│   ├── chroma.sqlite3      # SQLite database
│   ├── index/              # Vector indices
│   └── ...
│
└── backend/
    └── (Python code)
```

## 🔄 State Management

### Application State

```
┌─────────────────────────────────────────┐
│  RAGPipeline State                       │
├─────────────────────────────────────────┤
│  • pdf_loader: PDFLoader instance        │
│  • embedding_model: EmbeddingModel       │
│  • vector_store: VectorStore             │
│  • llm_config: LLMConfig                 │
│  • qa_chain: RetrievalQA chain           │
└─────────────────────────────────────────┘
```

### Persistent State

```
┌─────────────────────────────────────────┐
│  ChromaDB (chroma_db/)                   │
├─────────────────────────────────────────┤
│  • Document embeddings                   │
│  • Metadata (source, chunk_id)           │
│  • Collection configuration              │
└─────────────────────────────────────────┘

┌─────────────────────────────────────────┐
│  File System (data/)                     │
├─────────────────────────────────────────┤
│  • Original PDF files                    │
│  • Preserved for reference               │
└─────────────────────────────────────────┘
```

## ⚡ Performance Characteristics

### Latency Breakdown

```
Query Processing Time: 3-10 seconds
├── Embedding generation: 0.1s
├── Vector search: 0.2s
├── Context building: 0.1s
├── LLM inference: 2-8s (depends on model)
└── Response formatting: 0.1s
```

### Resource Usage

```
Memory Usage
├── Flask app: ~100MB
├── Embedding model: ~500MB
├── ChromaDB: ~100MB per 1000 chunks
├── Ollama llama3: ~8GB
└── Total: ~9GB typical
```

### Scalability

```
Documents: Unlimited (disk space limited)
Chunks: Millions (ChromaDB scales well)
Concurrent Users: 1 (Ollama single-threaded)
Response Time: Increases with context size
```

## 🔧 Configuration Points

```
┌─────────────────────────────────────────┐
│  Configurable Parameters                 │
├─────────────────────────────────────────┤
│  1. Chunking (pdf_loader.py)             │
│     • chunk_size: 1000                   │
│     • chunk_overlap: 200                 │
│                                          │
│  2. Retrieval (rag_pipeline.py)          │
│     • top_k: 5                           │
│     • use_llm: True                      │
│                                          │
│  3. LLM (llm_config.py)                  │
│     • model_name: "llama3"               │
│     • temperature: 0.7                   │
│     • base_url: "localhost:11434"        │
│                                          │
│  4. Embeddings (embeddings.py)           │
│     • model: "all-MiniLM-L6-v2"          │
│                                          │
│  5. Vector Store (vector_store.py)       │
│     • persist_directory: "../chroma_db"  │
│     • collection_name: "academic_docs"   │
└─────────────────────────────────────────┘
```

## 🚀 Deployment Options

### Option 1: Local Development (Current)
```
• Single machine
• Ollama local
• ChromaDB local
• Flask development server
```

### Option 2: Production Server
```
• Dedicated server
• Gunicorn/uWSGI
• Nginx reverse proxy
• Systemd service for Ollama
```

### Option 3: Docker Container
```
• Dockerfile for backend
• Docker Compose for services
• Volume mounts for data
• Network for inter-service communication
```

## 📈 Future Architecture Enhancements

### Planned Improvements

1. **Conversation History**
   - Store chat sessions
   - Context-aware follow-ups
   - Session management

2. **Multi-User Support**
   - User authentication
   - Per-user document collections
   - Access control

3. **Streaming Responses**
   - Real-time token streaming
   - Better UX for long answers
   - WebSocket support

4. **Caching Layer**
   - Cache frequent queries
   - Reduce LLM calls
   - Faster responses

5. **Monitoring**
   - Prometheus metrics
   - Grafana dashboards
   - Error tracking

## 🔗 Integration Points

### Current Integrations
- Ollama (LLM)
- ChromaDB (Vector Store)
- Sentence Transformers (Embeddings)
- LangChain (RAG Framework)

### Potential Integrations
- OpenAI API (Alternative LLM)
- Pinecone (Alternative Vector DB)
- Redis (Caching)
- PostgreSQL (User data)
- Elasticsearch (Full-text search)

## 📚 Technology Stack Summary

```
Frontend:
├── HTML5
├── CSS3 (Modern features)
└── Vanilla JavaScript

Backend:
├── Python 3.8+
├── Flask (Web framework)
├── LangChain (RAG framework)
└── Flask-CORS (CORS handling)

AI/ML:
├── Ollama (LLM server)
├── llama3 (Language model)
├── Sentence Transformers (Embeddings)
└── ChromaDB (Vector database)

Data Processing:
├── PyPDF2 (PDF parsing)
├── LangChain TextSplitter (Chunking)
└── NumPy (Numerical operations)
```
