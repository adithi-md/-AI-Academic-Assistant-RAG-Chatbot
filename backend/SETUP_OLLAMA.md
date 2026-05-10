# Ollama llama3 Setup Guide

This guide will help you set up Ollama with llama3 for the AI Academic Assistant chatbot.

## 📋 Prerequisites

- Python 3.8 or higher
- At least 8GB RAM (16GB recommended for llama3)
- 5GB free disk space for the model

## 🚀 Installation Steps

### Step 1: Install Ollama

#### Windows
1. Download Ollama from: https://ollama.ai/download
2. Run the installer
3. Ollama will start automatically as a service

#### macOS
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

#### Linux
```bash
curl -fsSL https://ollama.ai/install.sh | sh
```

### Step 2: Verify Ollama Installation

Open a terminal and run:
```bash
ollama --version
```

You should see the version number if installed correctly.

### Step 3: Pull the llama3 Model

```bash
ollama pull llama3
```

This will download the llama3 model (~4.7GB). It may take a few minutes depending on your internet connection.

### Step 4: Test Ollama

```bash
ollama run llama3
```

This will start an interactive chat. Type a message to test:
```
>>> Hello, how are you?
```

Press `Ctrl+D` or type `/bye` to exit.

### Step 5: Start Ollama Server (if not running)

Ollama usually runs as a background service. If needed, start it manually:

```bash
ollama serve
```

The server will run on `http://localhost:11434` by default.

## 🔧 Python Dependencies

Install the required Python packages:

```bash
cd backend
pip install -r requirements.txt
```

Key packages:
- `langchain` - For RAG orchestration
- `langchain-community` - Community integrations
- `ollama` - Python client for Ollama

## ✅ Verify Integration

Test the Ollama integration with Python:

```bash
cd backend
python llm_config.py
```

You should see:
```
✓ Initialized Ollama model: llama3
✓ LLM is ready to use
✓ Ollama connection successful
```

## 🎯 Start the Application

```bash
cd backend
python app.py
```

You should see:
```
============================================================
🚀 Starting AI Academic Assistant with Ollama llama3
============================================================

📊 System Status:
   LLM Available: ✓
   LLM Model: llama3
   Documents: 0
   Chunks: 0

🌐 Server starting on http://localhost:5000
============================================================
```

## 🔍 Troubleshooting

### Issue: "Ollama connection failed"

**Solution:**
1. Check if Ollama is running:
   ```bash
   curl http://localhost:11434
   ```
   Should return: `Ollama is running`

2. Restart Ollama:
   ```bash
   # Windows: Restart from system tray
   # macOS/Linux:
   pkill ollama
   ollama serve
   ```

### Issue: "Model not found"

**Solution:**
```bash
ollama pull llama3
```

### Issue: "Out of memory"

**Solution:**
- Close other applications
- Use a smaller model:
  ```bash
  ollama pull llama3:8b  # Smaller 8B parameter version
  ```
- Update `backend/llm_config.py`:
  ```python
  model_name = "llama3:8b"
  ```

### Issue: Slow responses

**Solution:**
1. Reduce chunk retrieval:
   - Edit `backend/rag_pipeline.py`
   - Change `top_k=5` to `top_k=3`

2. Adjust temperature:
   - Edit `backend/llm_config.py`
   - Change `temperature=0.7` to `temperature=0.3`

## 🎨 Alternative Models

You can use other Ollama models:

### Smaller/Faster Models
```bash
ollama pull mistral        # 7B parameters, faster
ollama pull phi3          # 3.8B parameters, very fast
```

### Larger/Better Models
```bash
ollama pull llama3:70b    # 70B parameters, better quality
ollama pull mixtral       # 8x7B MoE, good balance
```

Update `backend/llm_config.py`:
```python
model_name = "mistral"  # or "phi3", "llama3:70b", etc.
```

## 📊 Performance Tips

1. **GPU Acceleration**: Ollama automatically uses GPU if available (NVIDIA/AMD)

2. **Memory Management**: 
   - llama3 (8B): ~8GB RAM
   - llama3:70b: ~40GB RAM
   - mistral: ~5GB RAM

3. **Concurrent Requests**: Ollama handles one request at a time by default

4. **Model Caching**: First query is slower (model loading), subsequent queries are faster

## 🔗 Useful Commands

```bash
# List installed models
ollama list

# Remove a model
ollama rm llama3

# Show model info
ollama show llama3

# Update a model
ollama pull llama3

# Check Ollama logs
# Windows: Check Event Viewer
# macOS/Linux: journalctl -u ollama
```

## 📚 Additional Resources

- Ollama Documentation: https://github.com/ollama/ollama
- LangChain Documentation: https://python.langchain.com/
- Model Library: https://ollama.ai/library

## 🆘 Getting Help

If you encounter issues:
1. Check Ollama GitHub issues: https://github.com/ollama/ollama/issues
2. Verify Python dependencies: `pip list | grep -E "langchain|ollama"`
3. Test Ollama directly: `ollama run llama3`
4. Check server logs in the Flask console
