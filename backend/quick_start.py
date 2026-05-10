#!/usr/bin/env python3
"""
Quick start script for the AI Academic Assistant.
Checks prerequisites and guides through setup.
"""

import subprocess
import sys
import os
from pathlib import Path


def print_header(text):
    """Print a formatted header."""
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)


def print_step(number, text):
    """Print a step number."""
    print(f"\n[{number}] {text}")


def check_python_version():
    """Check if Python version is adequate."""
    print_step(1, "Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} (Need 3.8+)")
        return False


def check_ollama_installed():
    """Check if Ollama is installed."""
    print_step(2, "Checking Ollama installation...")
    try:
        result = subprocess.run(
            ["ollama", "--version"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if result.returncode == 0:
            print(f"✓ Ollama installed: {result.stdout.strip()}")
            return True
        else:
            print("✗ Ollama not found")
            return False
    except FileNotFoundError:
        print("✗ Ollama not installed")
        print("\n  Install from: https://ollama.ai/download")
        return False
    except Exception as e:
        print(f"✗ Error checking Ollama: {e}")
        return False


def check_ollama_running():
    """Check if Ollama server is running."""
    print_step(3, "Checking Ollama server...")
    try:
        import requests
        response = requests.get("http://localhost:11434", timeout=2)
        if response.status_code == 200:
            print("✓ Ollama server is running")
            return True
        else:
            print("✗ Ollama server not responding")
            return False
    except ImportError:
        print("⚠ requests package not installed (will check after pip install)")
        return None
    except Exception:
        print("✗ Ollama server not running")
        print("\n  Start with: ollama serve")
        return False


def check_llama3_model():
    """Check if llama3 model is pulled."""
    print_step(4, "Checking llama3 model...")
    try:
        result = subprocess.run(
            ["ollama", "list"],
            capture_output=True,
            text=True,
            timeout=5
        )
        if "llama3" in result.stdout:
            print("✓ llama3 model is available")
            return True
        else:
            print("✗ llama3 model not found")
            print("\n  Pull with: ollama pull llama3")
            return False
    except Exception as e:
        print(f"✗ Error checking models: {e}")
        return False


def install_dependencies():
    """Install Python dependencies."""
    print_step(5, "Installing Python dependencies...")
    try:
        print("\nThis may take a few minutes...")
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("✓ Dependencies installed successfully")
            return True
        else:
            print("✗ Error installing dependencies")
            print(result.stderr)
            return False
    except Exception as e:
        print(f"✗ Error: {e}")
        return False


def check_directories():
    """Check if required directories exist."""
    print_step(6, "Checking directories...")
    
    dirs = ["../data", "../chroma_db"]
    all_exist = True
    
    for dir_path in dirs:
        if os.path.exists(dir_path):
            print(f"✓ {dir_path} exists")
        else:
            print(f"⚠ {dir_path} doesn't exist (will be created automatically)")
    
    return True


def run_integration_tests():
    """Run integration tests."""
    print_step(7, "Running integration tests...")
    try:
        result = subprocess.run(
            [sys.executable, "test_integration.py"],
            capture_output=True,
            text=True,
            timeout=60
        )
        print(result.stdout)
        return result.returncode == 0
    except Exception as e:
        print(f"✗ Error running tests: {e}")
        return False


def main():
    """Main setup flow."""
    print_header("🚀 AI Academic Assistant - Quick Start")
    
    # Track results
    checks = []
    
    # Run checks
    checks.append(("Python Version", check_python_version()))
    checks.append(("Ollama Installed", check_ollama_installed()))
    
    ollama_running = check_ollama_running()
    if ollama_running is not None:
        checks.append(("Ollama Running", ollama_running))
    
    checks.append(("llama3 Model", check_llama3_model()))
    
    # Install dependencies
    print("\n" + "-"*60)
    install_deps = input("\nInstall Python dependencies? (y/n): ").lower().strip()
    if install_deps == 'y':
        checks.append(("Dependencies", install_dependencies()))
    else:
        print("⚠ Skipping dependency installation")
    
    checks.append(("Directories", check_directories()))
    
    # Run tests
    print("\n" + "-"*60)
    run_tests = input("\nRun integration tests? (y/n): ").lower().strip()
    if run_tests == 'y':
        checks.append(("Integration Tests", run_integration_tests()))
    else:
        print("⚠ Skipping integration tests")
    
    # Summary
    print_header("📊 Setup Summary")
    
    for check_name, passed in checks:
        if passed:
            print(f"✓ {check_name}")
        else:
            print(f"✗ {check_name}")
    
    passed_count = sum(1 for _, p in checks if p)
    total_count = len(checks)
    
    print(f"\n{passed_count}/{total_count} checks passed")
    
    # Next steps
    if passed_count == total_count:
        print_header("🎉 Setup Complete!")
        print("\nNext steps:")
        print("1. Start the server:")
        print("   python app.py")
        print("\n2. Open the frontend:")
        print("   Open frontend/index.html in your browser")
        print("\n3. Upload a PDF and start asking questions!")
        return 0
    else:
        print_header("⚠️  Setup Incomplete")
        print("\nPlease fix the failed checks above.")
        print("\nCommon issues:")
        print("• Ollama not installed: https://ollama.ai/download")
        print("• Ollama not running: ollama serve")
        print("• Model not pulled: ollama pull llama3")
        print("• Dependencies not installed: pip install -r requirements.txt")
        print("\nFor detailed help, see:")
        print("• SETUP_OLLAMA.md")
        print("• README.md")
        return 1


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\n⚠️  Setup interrupted by user")
        sys.exit(1)
