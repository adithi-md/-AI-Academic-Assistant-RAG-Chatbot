"""
Quick integration test to verify the complete system is working.
Run this to test all components before demo.
"""

import sys
import os

def test_imports():
    """Test all required imports."""
    print("🔍 Testing imports...")
    try:
        import flask
        import flask_cors
        from langchain.chains import RetrievalQA
        from langchain.schema import Document
        import chromadb
        from sentence_transformers import SentenceTransformer
        print("   ✓ All imports successful")
        return True
    except ImportError as e:
        print(f"   ✗ Import error: {e}")
        return False


def test_ollama_connection():
    """Test Ollama connection."""
    print("\n🔍 Testing Ollama connection...")
    try:
        import ollama
        # Try to list models
        models = ollama.list()
        print(f"   ✓ Ollama connected")
        
        # Check if phi3 is available
        model_names = [m['name'] for m in models.get('models', [])]
        if any('phi3' in name for name in model_names):
            print("   ✓ phi3 model found")
            return True
        else:
            print("   ⚠ phi3 model not found. Run: ollama pull phi3")
            return False
    except Exception as e:
        print(f"   ✗ Ollama error: {e}")
        print("   ⚠ Make sure Ollama is running: ollama serve")
        return False


def test_directories():
    """Test required directories exist."""
    print("\n🔍 Testing directories...")
    dirs = ['../data', '../chroma_db', '../conversations']
    all_exist = True
    
    for dir_path in dirs:
        if os.path.exists(dir_path):
            print(f"   ✓ {dir_path} exists")
        else:
            print(f"   ✗ {dir_path} missing")
            all_exist = False
    
    return all_exist


def test_conversation_manager():
    """Test conversation manager."""
    print("\n🔍 Testing conversation manager...")
    try:
        from conversation_manager import ConversationManager
        
        cm = ConversationManager()
        
        # Create conversation
        conv_id = cm.create_conversation("Test Chat")
        print(f"   ✓ Created conversation: {conv_id}")
        
        # Add message
        cm.add_message(conv_id, "user", "Test message")
        print("   ✓ Added message")
        
        # Get conversation
        conv = cm.get_conversation(conv_id)
        if conv and len(conv['messages']) == 1:
            print("   ✓ Retrieved conversation")
        
        # Delete conversation
        cm.delete_conversation(conv_id)
        print("   ✓ Deleted conversation")
        
        return True
    except Exception as e:
        print(f"   ✗ Conversation manager error: {e}")
        return False


def test_rag_pipeline():
    """Test RAG pipeline initialization."""
    print("\n🔍 Testing RAG pipeline...")
    try:
        from rag_pipeline import RAGPipeline
        
        rag = RAGPipeline(use_llm=False)  # Test without LLM first
        print("   ✓ RAG pipeline initialized")
        
        status = rag.get_status()
        print(f"   ✓ Status: {status['documents_count']} docs, {status['chunks_count']} chunks")
        
        return True
    except Exception as e:
        print(f"   ✗ RAG pipeline error: {e}")
        return False


def test_flask_app():
    """Test Flask app can be imported."""
    print("\n🔍 Testing Flask app...")
    try:
        # Just test import, don't run
        import app
        print("   ✓ Flask app imports successfully")
        return True
    except Exception as e:
        print(f"   ✗ Flask app error: {e}")
        return False


def main():
    """Run all tests."""
    print("="*70)
    print("🧪 AI ACADEMIC ASSISTANT - SYSTEM INTEGRATION TEST")
    print("="*70)
    
    results = []
    
    # Run tests
    results.append(("Imports", test_imports()))
    results.append(("Directories", test_directories()))
    results.append(("Conversation Manager", test_conversation_manager()))
    results.append(("RAG Pipeline", test_rag_pipeline()))
    results.append(("Flask App", test_flask_app()))
    results.append(("Ollama Connection", test_ollama_connection()))
    
    # Summary
    print("\n" + "="*70)
    print("📊 TEST SUMMARY")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status:8} - {test_name}")
    
    print("="*70)
    print(f"Result: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL TESTS PASSED! System is ready for demo!")
        print("\nNext steps:")
        print("1. Start Ollama: ollama serve")
        print("2. Start backend: python app.py")
        print("3. Open frontend: frontend/chat.html")
    else:
        print("\n⚠️  Some tests failed. Please fix issues before demo.")
        if not results[5][1]:  # Ollama test
            print("\n💡 Tip: Make sure Ollama is running and phi3 is installed:")
            print("   ollama serve")
            print("   ollama pull phi3")
    
    print("="*70)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
