# Usage Examples

This document provides practical examples of using the AI Academic Assistant chatbot.

## 🚀 Getting Started

### 1. Start Ollama (if not running)

```bash
ollama serve
```

### 2. Start the Backend

```bash
cd backend
python app.py
```

Expected output:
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

### 3. Open the Frontend

Open `frontend/index.html` in your browser.

## 📄 Example Workflow

### Scenario: Analyzing a Research Paper

#### Step 1: Upload a PDF

1. Click "Choose PDF File"
2. Select your research paper (e.g., `machine_learning_paper.pdf`)
3. Click "Upload Document"

**Expected Response:**
```
✓ Document uploaded successfully (23 chunks processed)
```

#### Step 2: Ask Questions

**Question 1: Overview**
```
What is the main contribution of this paper?
```

**Expected Answer:**
```
Based on the provided documents, the main contribution of this paper is 
the development of a novel deep learning architecture that improves image 
classification accuracy by 15% compared to existing methods. The authors 
introduce a new attention mechanism that allows the model to focus on 
relevant features while ignoring noise in the input data.

The key innovations include:
1. A multi-scale attention module
2. Efficient training procedure
3. State-of-the-art results on ImageNet dataset
```

**Question 2: Methodology**
```
Explain the methodology used in this research
```

**Expected Answer:**
```
The methodology consists of several key steps:

1. Data Collection: The researchers used the ImageNet dataset with 1.2 
   million training images across 1000 categories.

2. Model Architecture: They designed a convolutional neural network with 
   attention mechanisms at multiple scales.

3. Training Process: The model was trained for 100 epochs using SGD 
   optimizer with a learning rate of 0.01.

4. Evaluation: Performance was measured using top-1 and top-5 accuracy 
   metrics on the validation set.
```

**Question 3: Results**
```
What were the main findings?
```

**Question 4: Limitations**
```
What are the limitations mentioned in the paper?
```

## 🎯 Advanced Usage

### Multiple Documents

Upload multiple related papers:
1. `paper1_introduction.pdf`
2. `paper2_methodology.pdf`
3. `paper3_results.pdf`

Then ask comparative questions:
```
Compare the methodologies across all papers
```

```
What are the common findings in these papers?
```

### Specific Information Extraction

**Extract definitions:**
```
Define "transfer learning" as mentioned in the documents
```

**Extract statistics:**
```
What accuracy metrics are reported?
```

**Extract citations:**
```
What related work is cited in the introduction?
```

## 🔧 API Usage Examples

### Using cURL

#### Upload Document
```bash
curl -X POST http://localhost:5000/upload \
  -F "file=@research_paper.pdf"
```

Response:
```json
{
  "message": "Document uploaded successfully",
  "filename": "research_paper.pdf",
  "chunks": 23
}
```

#### Query
```bash
curl -X POST http://localhost:5000/query \
  -H "Content-Type: application/json" \
  -d '{
    "question": "What is the main contribution?"
  }'
```

Response:
```json
{
  "question": "What is the main contribution?",
  "answer": "Based on the provided documents...",
  "sources": [
    {
      "filename": "research_paper.pdf",
      "filepath": "/data/research_paper.pdf"
    }
  ],
  "method": "llm_powered"
}
```

#### List Documents
```bash
curl http://localhost:5000/documents
```

Response:
```json
{
  "documents": [
    "research_paper.pdf",
    "another_paper.pdf"
  ]
}
```

#### System Status
```bash
curl http://localhost:5000/status
```

Response:
```json
{
  "llm_available": true,
  "llm_model": "llama3",
  "documents_count": 2,
  "chunks_count": 45,
  "retrieval_k": 5
}
```

### Using Python

```python
import requests

BASE_URL = "http://localhost:5000"

# Upload document
with open("research_paper.pdf", "rb") as f:
    files = {"file": f}
    response = requests.post(f"{BASE_URL}/upload", files=files)
    print(response.json())

# Ask question
data = {"question": "What is the main contribution?"}
response = requests.post(f"{BASE_URL}/query", json=data)
result = response.json()

print(f"Question: {result['question']}")
print(f"Answer: {result['answer']}")
print(f"Sources: {result['sources']}")
```

### Using JavaScript (Frontend)

```javascript
// Upload document
async function uploadDocument(file) {
    const formData = new FormData();
    formData.append('file', file);
    
    const response = await fetch('http://localhost:5000/upload', {
        method: 'POST',
        body: formData
    });
    
    return await response.json();
}

// Ask question
async function askQuestion(question) {
    const response = await fetch('http://localhost:5000/query', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ question })
    });
    
    return await response.json();
}

// Usage
const result = await askQuestion("What is machine learning?");
console.log(result.answer);
```

## 💡 Tips for Better Results

### 1. Ask Specific Questions

❌ **Bad:** "Tell me about the paper"
✅ **Good:** "What methodology was used to evaluate the model?"

### 2. Reference Document Sections

✅ "Summarize the results section"
✅ "What does the introduction say about related work?"

### 3. Ask Follow-up Questions

```
Q1: What is the proposed architecture?
Q2: How does this architecture differ from previous approaches?
Q3: What are the computational requirements?
```

### 4. Request Specific Formats

✅ "List the main contributions as bullet points"
✅ "Summarize the methodology in 3 sentences"
✅ "Create a table comparing the results"

### 5. Clarify When Needed

If the answer is unclear:
```
Can you explain that in simpler terms?
```

```
What specific evidence supports this claim?
```

## 🎓 Academic Use Cases

### Literature Review
```
Summarize the key findings of this paper for a literature review
```

### Methodology Understanding
```
Explain the experimental setup in detail
```

### Results Analysis
```
What statistical tests were used and what were the p-values?
```

### Citation Finding
```
What papers are cited in the related work section?
```

### Concept Clarification
```
Define the technical terms used in this paper
```

## 🔍 Troubleshooting Examples

### No Answer Found

**Question:** "What is quantum computing?"
**Answer:** "I don't have enough information in the provided documents to answer this question accurately."

**Solution:** Upload relevant documents about quantum computing.

### Vague Answer

**Question:** "What is this about?"
**Answer:** [Generic response]

**Solution:** Ask more specific questions:
- "What is the research question?"
- "What problem does this paper address?"

### Wrong Context

**Question:** "What are the results?"
**Answer:** [Results from wrong paper]

**Solution:** Be more specific:
- "What are the results in the Smith et al. paper?"
- "What accuracy was achieved in the experiments?"

## 📊 Performance Benchmarks

### Typical Response Times

| Operation | Time | Notes |
|-----------|------|-------|
| Upload 10-page PDF | 2-3s | Depends on PDF complexity |
| Upload 50-page PDF | 8-12s | More pages = more chunks |
| Simple query | 3-5s | "What is X?" |
| Complex query | 8-15s | Requires more context |
| First query (cold start) | 10-20s | Model loading |

### Accuracy Tips

1. **Upload quality PDFs**: Text-based PDFs work better than scanned images
2. **Relevant documents**: Upload papers related to your questions
3. **Chunk size**: Default 1000 chars works well for most papers
4. **Retrieval count**: 5 chunks (default) balances context and speed

## 🚀 Next Steps

1. Try the examples above with your own documents
2. Experiment with different question styles
3. Adjust configuration for your use case
4. Integrate the API into your own applications

## 📚 Additional Resources

- [README.md](README.md) - Full documentation
- [SETUP_OLLAMA.md](backend/SETUP_OLLAMA.md) - Ollama setup guide
- [API Documentation](#-api-usage-examples) - API reference
