"""
Integration test script for the RAG pipeline with Ollama llama3.
Run this to verify your setup is working correctly.
"""

import sys
import os

def test_imports():
    """Test if all required packages are installed."""
    print("Testing imports...")
    try:
        import flask
        import langchain
        import chromadb
        import sentence_transformers
        from langchain_community.llms import Ollama
        print("✓ All packages imported successfully")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        print("Run: pip install -r requirements.txt")
        return False


def test_ollama_connection():
    """Test connection to Ollama server."""
    print("\nTesting Ollama connection...")
    try:
        from langchain_community.llms import Ollama
        llm = Ollama(model="llama3")
        response = llm.invoke("Say 'Hello' in one word")
        print(f"✓ Ollama connected successfully")
        print(f"  Response: {response[:100]}")
        return True
    except Exception as e:
        print(f"✗ Ollama connection failed: {e}")
        print("\nTroubleshooting:")
        print("1. Install Ollama: https://ollama.ai/download")
        print("2. Start server: ollama serve")
        print("3. Pull model: ollama pull llama3")
        return False


def test_embeddings():
    """Test embedding model."""
    print("\nTesting embedding model...")
    try:
        from embeddings import EmbeddingModel
        model = EmbeddingModel()
        embedding = model.embed_text("test")
        print(f"✓ Embeddings working (dimension: {len(embedding)})")
        return True
    except Exception as e:
        print(f"✗ Embedding error: {e}")
        return False


def test_vector_store():
    """Test vector store."""
    print("\nTesting vector store...")
    try:
        from vector_store import VectorStore
        from embeddings import EmbeddingModel
        
        embedding_model = EmbeddingModel()
        store = VectorStore(
            persist_directory='../chroma_db_test',
            collection_name='test_collection',
            embedding_function=embedding_model
        )
        
        # Add test document
        test_docs = [{
            'content': 'Machine learning is a subset of artificial intelligence.',
            'metadata': {'source': 'test.pdf'}
        }]
        store.add_documents(test_docs)
        
        # Search
        results = store.similarity_search('What is machine learning?', k=1)
        
        # Cleanup
        store.delete_collection()
        
        print(f"✓ Vector store working (found {len(results)} results)")
        return True
    except Exception as e:
        print(f"✗ Vector store error: {e}")
        return False


def test_rag_pipeline():
    """Test RAG pipeline."""
    print("\nTesting RAG pipeline...")
    try:
        from rag_pipeline import RAGPipeline
        
        pipeline = RAGPipeline(
            data_dir='../data',
            db_dir='../chroma_db',
            use_llm=True
        )
        
        status = pipeline.get_status()
        print(f"✓ RAG pipeline initialized")
        print(f"  LLM Available: {status['llm_available']}")
        print(f"  Model: {status['llm_model']}")
        print(f"  Documents: {status['documents_count']}")
        print(f"  Chunks: {status['chunks_count']}")
        
        return True
    except Exception as e:
        print(f"✗ RAG pipeline error: {e}")
        return False


def main():
    """Run all tests."""
    print("="*60)
    print("🧪 AI Academic Assistant - Integration Tests")
    print("="*60)
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Ollama Connection", test_ollama_connection()))
    results.append(("Embeddings", test_embeddings()))
    results.append(("Vector Store", test_vector_store()))
    results.append(("RAG Pipeline", test_rag_pipeline()))
    
    # Summary
    print("\n" + "="*60)
    print("📊 Test Summary")
    print("="*60)
    
    for test_name, passed in results:
        status = "✓ PASS" if passed else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    total = len(results)
    passed = sum(1 for _, p in results if p)
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 All tests passed! Your setup is ready.")
        print("\nNext steps:")
        print("1. Place PDF files in the 'data' directory")
        print("2. Run: python app.py")
        print("3. Open frontend/index.html in your browser")
        return 0
    else:
        print("\n⚠️  Some tests failed. Please fix the issues above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
