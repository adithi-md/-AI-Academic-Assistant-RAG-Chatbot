"""
Embedding model for converting text to vector representations.
Supports multiple embedding providers.
"""

from typing import List
import numpy as np


class EmbeddingModel:
    """Handles text embedding generation."""
    
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        """
        Initialize embedding model.
        
        Args:
            model_name: Name of the embedding model to use
        """
        self.model_name = model_name
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load the embedding model."""
        try:
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(self.model_name)
            print(f"Loaded embedding model: {self.model_name}")
        except ImportError:
            print("Warning: sentence-transformers not installed. Install with: pip install sentence-transformers")
            self.model = None
        except Exception as e:
            print(f"Error loading embedding model: {str(e)}")
            self.model = None
    
    def embed_text(self, text: str) -> List[float]:
        """
        Generate embedding for a single text.
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector
        """
        if self.model is None:
            # Fallback to random embeddings for testing
            return self._random_embedding()
        
        try:
            embedding = self.model.encode(text, convert_to_numpy=True)
            return embedding.tolist()
        except Exception as e:
            print(f"Error generating embedding: {str(e)}")
            return self._random_embedding()
    
    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """
        Generate embeddings for multiple texts.
        
        Args:
            texts: List of input texts
            
        Returns:
            List of embedding vectors
        """
        if self.model is None:
            return [self._random_embedding() for _ in texts]
        
        try:
            embeddings = self.model.encode(texts, convert_to_numpy=True)
            return embeddings.tolist()
        except Exception as e:
            print(f"Error generating embeddings: {str(e)}")
            return [self._random_embedding() for _ in texts]
    
    def _random_embedding(self, dim: int = 384) -> List[float]:
        """
        Generate random embedding for testing purposes.
        
        Args:
            dim: Embedding dimension
            
        Returns:
            Random embedding vector
        """
        return np.random.randn(dim).tolist()
    
    def get_embedding_dimension(self) -> int:
        """
        Get the dimension of embeddings produced by this model.
        
        Returns:
            Embedding dimension
        """
        if self.model is None:
            return 384  # Default dimension
        
        try:
            return self.model.get_sentence_embedding_dimension()
        except:
            return 384
    
    def __call__(self, text: str) -> List[float]:
        """
        Make the class callable for compatibility with vector stores.
        
        Args:
            text: Input text
            
        Returns:
            Embedding vector
        """
        return self.embed_text(text)
