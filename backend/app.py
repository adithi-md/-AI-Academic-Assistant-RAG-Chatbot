"""
Main Flask application - ULTRA-STABLE DEMO VERSION
ALWAYS returns valid responses, never crashes frontend
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from rag_pipeline import RAGPipeline
from conversation_manager import ConversationManager
import os
import time

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Initialize components with error handling
try:
    rag_pipeline = RAGPipeline(use_llm=True)
    conversation_manager = ConversationManager()
    print("✓ Components initialized successfully")
except Exception as e:
    print(f"⚠ Warning during initialization: {e}")
    rag_pipeline = None
    conversation_manager = None

# Disable Flask debug logging for production
import logging
log = logging.getLogger('werkzeug')
log.setLevel(logging.ERROR)


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint - ALWAYS returns 200."""
    try:
        if rag_pipeline:
            status = rag_pipeline.get_status()
            return jsonify({
                "status": "healthy",
                "service": "AI Academic Assistant",
                "version": "2.0-stable",
                "llm_enabled": status.get('llm_available', False),
                "llm_model": status.get('llm_model', 'phi3'),
                "documents": status.get('documents_count', 0),
                "chunks": status.get('chunks_count', 0),
                "ready": True
            }), 200
        else:
            return jsonify({
                "status": "initializing",
                "service": "AI Academic Assistant",
                "ready": False
            }), 200
    except Exception as e:
        return jsonify({
            "status": "degraded",
            "service": "AI Academic Assistant",
            "error": str(e),
            "ready": False
        }), 200


@app.route('/upload', methods=['POST'])
def upload_document():
    """Upload and process PDF documents - STABLE with error handling."""
    start_time = time.time()
    
    try:
        if 'file' not in request.files:
            return jsonify({
                "success": False,
                "error": "No file provided"
            }), 200  # Return 200 to keep frontend stable
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({
                "success": False,
                "error": "Empty filename"
            }), 200
        
        if not file.filename.endswith('.pdf'):
            return jsonify({
                "success": False,
                "error": "Only PDF files supported"
            }), 200
        
        # Save file
        os.makedirs('../data', exist_ok=True)
        filepath = os.path.join('../data', file.filename)
        file.save(filepath)
        
        # Process with RAG pipeline
        if rag_pipeline:
            result = rag_pipeline.add_document(filepath)
            processing_time = round(time.time() - start_time, 2)
            
            return jsonify({
                "success": True,
                "message": "Document uploaded successfully",
                "filename": file.filename,
                "chunks": result,
                "processing_time": processing_time
            }), 200
        else:
            return jsonify({
                "success": False,
                "error": "System not ready"
            }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "error": f"Upload failed: {str(e)}"
        }), 200  # Always return 200


@app.route('/query', methods=['POST'])
def query():
    """
    Query endpoint - ALWAYS returns valid response.
    Works even if Ollama is unavailable (automatic fallback).
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data or 'question' not in data:
            return jsonify({
                "question": "",
                "answer": "Please provide a question.",
                "sources": [],
                "method": "error"
            }), 200
        
        question = data['question']
        
        # Check if RAG pipeline is available
        if not rag_pipeline:
            return jsonify({
                "question": question,
                "answer": "System is initializing. Please wait a moment and try again.",
                "sources": [],
                "method": "initializing"
            }), 200
        
        # Process query with automatic fallback
        result = rag_pipeline.query(question)
        
        # Ensure result always has required fields
        if not result.get('answer'):
            result['answer'] = "Unable to generate response. Please try again."
        if 'sources' not in result:
            result['sources'] = []
        if 'method' not in result:
            result['method'] = 'unknown'
        
        result['question'] = question
        result['response_time'] = round(time.time() - start_time, 2)
        
        return jsonify(result), 200
        
    except Exception as e:
        # CRITICAL: Always return valid JSON, never crash
        return jsonify({
            "question": data.get('question', '') if data else '',
            "answer": "Service temporarily unavailable. Please ensure documents are uploaded and try again.",
            "sources": [],
            "method": "error",
            "error_detail": str(e)
        }), 200


@app.route('/chat', methods=['POST'])
def chat():
    """
    Chat endpoint with conversation memory - STABLE version.
    """
    start_time = time.time()
    
    try:
        data = request.get_json()
        
        if not data or 'message' not in data:
            return jsonify({
                "success": False,
                "message": "Please provide a message.",
                "error": "No message provided"
            }), 200
        
        message = data['message']
        conversation_id = data.get('conversation_id')
        
        # Create new conversation if needed
        if not conversation_id and conversation_manager:
            conversation_id = conversation_manager.create_conversation()
        
        # Add user message
        if conversation_manager and conversation_id:
            conversation_manager.add_message(conversation_id, "user", message)
        
        # Get response from RAG pipeline
        if rag_pipeline:
            response = rag_pipeline.query(message)
            
            # Add assistant message
            if conversation_manager and conversation_id:
                conversation_manager.add_message(
                    conversation_id, 
                    "assistant", 
                    response.get('answer', ''),
                    sources=response.get('sources', []),
                    metadata={
                        "method": response.get('method'),
                        "cached": response.get('cached', False),
                        "response_time": round(time.time() - start_time, 2)
                    }
                )
            
            response_time = round(time.time() - start_time, 2)
            
            return jsonify({
                "success": True,
                "conversation_id": conversation_id,
                "message": response.get('answer', 'No response generated'),
                "sources": response.get('sources', []),
                "cached": response.get('cached', False),
                "response_time": response_time,
                "timestamp": time.time()
            }), 200
        else:
            return jsonify({
                "success": False,
                "message": "System not ready. Please try again.",
                "error": "RAG pipeline unavailable"
            }), 200
        
    except Exception as e:
        return jsonify({
            "success": False,
            "message": "An error occurred. Please try again.",
            "error": str(e)
        }), 200


@app.route('/conversations', methods=['GET'])
def get_conversations():
    """Get all conversations."""
    try:
        if conversation_manager:
            conversations = conversation_manager.get_all_conversations()
            return jsonify({
                "success": True,
                "conversations": conversations
            }), 200
        else:
            return jsonify({
                "success": False,
                "conversations": []
            }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "conversations": [],
            "error": str(e)
        }), 200


@app.route('/conversations/<conversation_id>', methods=['GET'])
def get_conversation(conversation_id):
    """Get a specific conversation."""
    try:
        if conversation_manager:
            conversation = conversation_manager.get_conversation(conversation_id)
            if conversation:
                return jsonify({
                    "success": True,
                    "conversation": conversation
                }), 200
        
        return jsonify({
            "success": False,
            "error": "Conversation not found"
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 200


@app.route('/conversations/<conversation_id>', methods=['DELETE'])
def delete_conversation(conversation_id):
    """Delete a conversation."""
    try:
        if conversation_manager:
            success = conversation_manager.delete_conversation(conversation_id)
            return jsonify({
                "success": success,
                "message": "Conversation deleted" if success else "Not found"
            }), 200
        
        return jsonify({
            "success": False,
            "error": "Service unavailable"
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 200


@app.route('/conversations/new', methods=['POST'])
def new_conversation():
    """Create a new conversation."""
    try:
        if conversation_manager:
            data = request.get_json() or {}
            title = data.get('title', 'New Chat')
            
            conversation_id = conversation_manager.create_conversation(title)
            
            return jsonify({
                "success": True,
                "conversation_id": conversation_id
            }), 200
        
        return jsonify({
            "success": False,
            "error": "Service unavailable"
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 200


@app.route('/documents', methods=['GET'])
def list_documents():
    """List all uploaded documents."""
    try:
        if rag_pipeline:
            documents = rag_pipeline.list_documents()
            return jsonify({
                "success": True,
                "documents": documents
            }), 200
        
        return jsonify({
            "success": True,
            "documents": []
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "documents": [],
            "error": str(e)
        }), 200


@app.route('/status', methods=['GET'])
def get_status():
    """Get detailed system status."""
    try:
        if rag_pipeline:
            status = rag_pipeline.get_status()
            if conversation_manager:
                status['conversations_count'] = len(conversation_manager.get_all_conversations())
            return jsonify({
                "success": True,
                "status": status
            }), 200
        
        return jsonify({
            "success": False,
            "status": {}
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 200


@app.route('/clear-cache', methods=['POST'])
def clear_cache():
    """Clear response cache."""
    try:
        if rag_pipeline and hasattr(rag_pipeline, 'response_cache'):
            rag_pipeline.response_cache.clear()
            return jsonify({
                "success": True,
                "message": "Cache cleared"
            }), 200
        
        return jsonify({
            "success": False,
            "message": "Cache not available"
        }), 200
    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 200


if __name__ == '__main__':
    print("\n" + "="*70)
    print("🚀 AI ACADEMIC ASSISTANT - ULTRA-STABLE DEMO VERSION")
    print("="*70)
    
    if rag_pipeline:
        status = rag_pipeline.get_status()
        print(f"\n📊 System Status:")
        print(f"   ✓ Model: {status.get('llm_model', 'phi3')} (ultra-fast)")
        print(f"   ✓ LLM: {'Available' if status.get('llm_available') else 'Fallback Mode'}")
        print(f"   ✓ Documents: {status.get('documents_count', 0)}")
        print(f"   ✓ Chunks: {status.get('chunks_count', 0)}")
        print(f"   ✓ Retrieval: {status.get('retrieval_k', 2)} chunks (optimized)")
        print(f"   ✓ Conversation Memory: Enabled")
        print(f"   ✓ Auto Fallback: Enabled")
        print(f"   ✓ Stability: Maximum")
        
        if not status.get('llm_available'):
            print("\n⚠️  Ollama not available - Using fallback mode")
            print("   Chatbot will still work using document retrieval")
    else:
        print("\n⚠️  System initializing...")
    
    # Get port from environment variable (for Render/Heroku deployment)
    port = int(os.environ.get('PORT', 5000))
    host = os.environ.get('HOST', '0.0.0.0')
    
    print(f"\n🌐 Server: http://{host}:{port}")
    print(f"🎨 Frontend: Open frontend/chat.html or frontend/index.html")
    print(f"📝 Note: Chatbot works even without Ollama!")
    print(f"🚀 Production Mode: {'Yes' if os.environ.get('PORT') else 'Development'}")
    print("="*70 + "\n")
    
    # Run with production settings
    app.run(debug=False, host=host, port=port, threaded=True)
