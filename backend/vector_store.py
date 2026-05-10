"""
Vector store implementation using ChromaDB.
Handles storage and retrieval of document embeddings.
"""

from typing import List, Dict, Optional
import chromadb
from chromadb.config import Settings
import uuid


class VectorStore:
    """ChromaDB-based vector store for document embeddings."""
    
    def __init__(self, 
                 persist_directory: str = '../chroma_db',
                 collection_name: str = 'academic_documents',
                 embedding_function=None):
        """
        Initialize vector store.
        
        Args:
            persist_directory: Directory to persist the database
            collection_name: Name of the collection
            embedding_function: Function to generate embeddings
        """
        self.persist_directory = persist_directory
        self.collection_name = collection_name
        self.embedding_function = embedding_function
        
        # Initialize ChromaDB client
        self.client = chromadb.PersistentClient(
            path=persist_directory,
            settings=Settings(
                anonymized_telemetry=False,
                allow_reset=True
            )
        )
        
        # Get or create collection
        self.collection = self._get_or_create_collection()
    
    def _get_or_create_collection(self):
        """Get existing collection or create new one."""
        try:
            collection = self.client.get_collection(
                name=self.collection_name
            )
            print(f"Loaded existing collection: {self.collection_name}")
        except:
            collection = self.client.create_collection(
                name=self.collection_name,
                metadata={"description": "Academic documents for RAG"}
            )
            print(f"Created new collection: {self.collection_name}")
        
        return collection
    
    def add_documents(self, documents: List[Dict]):
        """
        Add documents to the vector store.
        
        Args:
            documents: List of document dictionaries with 'content' and 'metadata'
        """
        if not documents:
            return
        
        ids = []
        texts = []
        metadatas = []
        embeddings = []
        
        for doc in documents:
            doc_id = str(uuid.uuid4())
            ids.append(doc_id)
            texts.append(doc['content'])
            metadatas.append(doc['metadata'])
            
            # Generate embedding
            if self.embedding_function:
                embedding = self.embedding_function(doc['content'])
                embeddings.append(embedding)
        
        # Add to collection
        if embeddings:
            self.collection.add(
                ids=ids,
                documents=texts,
                metadatas=metadatas,
                embeddings=embeddings
            )
        else:
            self.collection.add(
                ids=ids,
                documents=texts,
                metadatas=metadatas
            )
        
        print(f"Added {len(documents)} documents to vector store")
    
    def similarity_search(self, 
                         query: str, 
                         k: int = 5,
                         filter_dict: Optional[Dict] = None) -> List[Dict]:
        """
        Search for similar documents.
        
        Args:
            query: Query text
            k: Number of results to return
            filter_dict: Optional metadata filter
            
        Returns:
            List of similar documents with metadata
        """
        # Generate query embedding
        if self.embedding_function:
            query_embedding = self.embedding_function(query)
        else:
            query_embedding = None
        
        # Search
        results = self.collection.query(
            query_embeddings=[query_embedding] if query_embedding else None,
            query_texts=[query] if not query_embedding else None,
            n_results=k,
            where=filter_dict
        )
        
        # Format results
        documents = []
        if results['documents'] and results['documents'][0]:
            for i in range(len(results['documents'][0])):
                doc = {
                    'content': results['documents'][0][i],
                    'metadata': results['metadatas'][0][i] if results['metadatas'] else {},
                    'distance': results['distances'][0][i] if results['distances'] else None
                }
                documents.append(doc)
        
        return documents
    
    def delete_collection(self):
        """Delete the entire collection."""
        self.client.delete_collection(name=self.collection_name)
        print(f"Deleted collection: {self.collection_name}")
    
    def is_empty(self) -> bool:
        """
        Check if the collection is empty.
        
        Returns:
            True if collection has no documents
        """
        count = self.collection.count()
        return count == 0
    
    def get_count(self) -> int:
        """
        Get the number of documents in the collection.
        
        Returns:
            Document count
        """
        return self.collection.count()
    
    def reset(self):
        """Reset the vector store (delete and recreate collection)."""
        self.delete_collection()
        self.collection = self._get_or_create_collection()
        print("Vector store reset complete")
