"""
Quick system check without requiring all dependencies.
"""

import os
import sys

def check_directories():
    """Check if required directories exist."""
    print("📁 Checking directories...")
    dirs = {
        '../data': 'PDF storage',
        '../chroma_db': 'Vector database',
        '../conversations': 'Chat history'
    }
    
    all_good = True
    for dir_path, purpose in dirs.items():
        exists = os.path.exists(dir_path)
        status = "✓" if exists else "✗"
        print(f"   {status} {dir_path} ({purpose})")
        if not exists:
            all_good = False
    
    return all_good


def check_files():
    """Check if key files exist."""
    print("\n📄 Checking key files...")
    files = {
        'app.py': 'Main Flask app',
        'conversation_manager.py': 'Chat history',
        'rag_pipeline.py': 'RAG pipeline',
        'llm_config.py': 'LLM config',
        'requirements.txt': 'Dependencies',
        '../frontend/chat.html': 'ChatGPT UI',
        '../frontend/index.html': 'Simple UI'
    }
    
    all_good = True
    for file_path, purpose in files.items():
        exists = os.path.exists(file_path)
        status = "✓" if exists else "✗"
        print(f"   {status} {file_path} ({purpose})")
        if not exists:
            all_good = False
    
    return all_good


def check_ollama():
    """Check if Ollama is accessible."""
    print("\n🤖 Checking Ollama...")
    try:
        import urllib.request
        import json
        
        # Try to connect to Ollama
        try:
            response = urllib.request.urlopen('http://localhost:11434/api/tags', timeout=2)
            data = json.loads(response.read())
            print("   ✓ Ollama is running")
            
            # Check for phi3
            models = data.get('models', [])
            model_names = [m.get('name', '') for m in models]
            
            has_phi3 = any('phi3' in name for name in model_names)
            if has_phi3:
                print("   ✓ phi3 model found")
                return True
            else:
                print("   ⚠ phi3 model not found")
                print("   → Run: ollama pull phi3")
                return False
                
        except Exception as e:
            print("   ✗ Ollama not running")
            print("   → Run: ollama serve")
            return False
            
    except Exception as e:
        print(f"   ✗ Error checking Ollama: {e}")
        return False


def check_python_version():
    """Check Python version."""
    print("\n🐍 Checking Python version...")
    version = sys.version_info
    version_str = f"{version.major}.{version.minor}.{version.micro}"
    
    if version.major >= 3 and version.minor >= 8:
        print(f"   ✓ Python {version_str} (compatible)")
        return True
    else:
        print(f"   ✗ Python {version_str} (need 3.8+)")
        return False


def main():
    """Run all checks."""
    print("="*70)
    print("🔍 AI ACADEMIC ASSISTANT - QUICK SYSTEM CHECK")
    print("="*70)
    print()
    
    results = []
    results.append(check_python_version())
    results.append(check_directories())
    results.append(check_files())
    results.append(check_ollama())
    
    print("\n" + "="*70)
    print("📊 SUMMARY")
    print("="*70)
    
    passed = sum(results)
    total = len(results)
    
    if passed == total:
        print(f"✅ All checks passed ({passed}/{total})")
        print("\n🎉 System is ready!")
        print("\nNext steps:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Start backend: python app.py")
        print("3. Open frontend: ../frontend/chat.html")
    else:
        print(f"⚠️  {total - passed} check(s) failed ({passed}/{total} passed)")
        print("\n📝 Fix the issues above before starting.")
    
    print("="*70)
    
    return passed == total


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
