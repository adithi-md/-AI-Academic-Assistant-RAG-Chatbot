"""
Conversation Manager for chat history and session management.
Handles conversation storage, retrieval, and memory.
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional
import uuid


class ConversationManager:
    """Manages conversation history and sessions."""
    
    def __init__(self, storage_dir: str = '../conversations'):
        """
        Initialize conversation manager.
        
        Args:
            storage_dir: Directory to store conversation files
        """
        self.storage_dir = storage_dir
        os.makedirs(storage_dir, exist_ok=True)
        self.conversations_file = os.path.join(storage_dir, 'conversations.json')
        self._ensure_storage()
    
    def _ensure_storage(self):
        """Ensure storage file exists."""
        if not os.path.exists(self.conversations_file):
            with open(self.conversations_file, 'w') as f:
                json.dump([], f)
    
    def create_conversation(self, title: str = "New Chat") -> str:
        """
        Create a new conversation.
        
        Args:
            title: Conversation title
            
        Returns:
            Conversation ID
        """
        conversation_id = str(uuid.uuid4())
        conversation = {
            "id": conversation_id,
            "title": title,
            "created_at": datetime.now().isoformat(),
            "updated_at": datetime.now().isoformat(),
            "messages": []
        }
        
        conversations = self._load_conversations()
        conversations.insert(0, conversation)
        self._save_conversations(conversations)
        
        return conversation_id
    
    def add_message(self, conversation_id: str, role: str, content: str, 
                   sources: List[Dict] = None, metadata: Dict = None):
        """
        Add a message to a conversation.
        
        Args:
            conversation_id: Conversation ID
            role: Message role (user/assistant)
            content: Message content
            sources: Source documents
            metadata: Additional metadata
        """
        conversations = self._load_conversations()
        
        for conv in conversations:
            if conv['id'] == conversation_id:
                message = {
                    "role": role,
                    "content": content,
                    "timestamp": datetime.now().isoformat(),
                    "sources": sources or [],
                    "metadata": metadata or {}
                }
                conv['messages'].append(message)
                conv['updated_at'] = datetime.now().isoformat()
                
                # Update title from first user message
                if role == "user" and len(conv['messages']) == 1:
                    conv['title'] = content[:50] + "..." if len(content) > 50 else content
                
                break
        
        self._save_conversations(conversations)
    
    def get_conversation(self, conversation_id: str) -> Optional[Dict]:
        """
        Get a conversation by ID.
        
        Args:
            conversation_id: Conversation ID
            
        Returns:
            Conversation dict or None
        """
        conversations = self._load_conversations()
        for conv in conversations:
            if conv['id'] == conversation_id:
                return conv
        return None
    
    def get_all_conversations(self) -> List[Dict]:
        """
        Get all conversations (metadata only).
        
        Returns:
            List of conversation metadata
        """
        conversations = self._load_conversations()
        return [{
            "id": conv['id'],
            "title": conv['title'],
            "created_at": conv['created_at'],
            "updated_at": conv['updated_at'],
            "message_count": len(conv['messages'])
        } for conv in conversations]
    
    def delete_conversation(self, conversation_id: str) -> bool:
        """
        Delete a conversation.
        
        Args:
            conversation_id: Conversation ID
            
        Returns:
            True if deleted, False otherwise
        """
        conversations = self._load_conversations()
        original_length = len(conversations)
        conversations = [c for c in conversations if c['id'] != conversation_id]
        
        if len(conversations) < original_length:
            self._save_conversations(conversations)
            return True
        return False
    
    def get_conversation_summary(self, conversation_id: str) -> str:
        """
        Generate a summary of the conversation.
        
        Args:
            conversation_id: Conversation ID
            
        Returns:
            Summary string
        """
        conv = self.get_conversation(conversation_id)
        if not conv:
            return ""
        
        messages = conv['messages']
        if not messages:
            return "Empty conversation"
        
        # Simple summary: first user message + message count
        first_user_msg = next((m['content'] for m in messages if m['role'] == 'user'), "")
        summary = f"{first_user_msg[:100]}... ({len(messages)} messages)"
        return summary
    
    def get_recent_context(self, conversation_id: str, max_messages: int = 5) -> List[Dict]:
        """
        Get recent messages for context.
        
        Args:
            conversation_id: Conversation ID
            max_messages: Maximum number of messages to return
            
        Returns:
            List of recent messages
        """
        conv = self.get_conversation(conversation_id)
        if not conv:
            return []
        
        messages = conv['messages'][-max_messages:]
        return messages
    
    def _load_conversations(self) -> List[Dict]:
        """Load conversations from storage."""
        try:
            with open(self.conversations_file, 'r') as f:
                return json.load(f)
        except:
            return []
    
    def _save_conversations(self, conversations: List[Dict]):
        """Save conversations to storage."""
        with open(self.conversations_file, 'w') as f:
            json.dump(conversations, f, indent=2)
