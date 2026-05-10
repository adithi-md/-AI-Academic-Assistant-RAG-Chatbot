"""
LLM configuration and initialization module.
ULTRA-OPTIMIZED for fast inference with phi3 model.
"""

from langchain_community.llms import Ollama
from langchain.prompts import PromptTemplate
from typing import Optional


class LLMConfig:
    """Configuration and initialization for LLM models - OPTIMIZED for speed."""
    
    def __init__(self, 
                 model_name: str = "phi3",
                 base_url: str = "http://localhost:11434",
                 temperature: float = 0.3):
        """
        Initialize LLM configuration with speed optimizations.
        
        Args:
            model_name: Name of the Ollama model (default: phi3 for ultra-fast inference)
            base_url: Ollama server URL
            temperature: Sampling temperature (lower = faster, more deterministic)
        """
        self.model_name = model_name
        self.base_url = base_url
        self.temperature = temperature
        self.llm = None
        self._initialize_llm()
    
    def _initialize_llm(self):
        """Initialize the Ollama LLM with speed optimizations."""
        try:
            self.llm = Ollama(
                model=self.model_name,
                base_url=self.base_url,
                temperature=self.temperature,
                num_predict=512,  # Limit response length for speed
                top_k=20,  # Reduce sampling space for faster generation
                top_p=0.9,  # Nucleus sampling for quality
                repeat_penalty=1.1  # Prevent repetition
            )
        except Exception:
            # Silent fail for production speed
            self.llm = None
    
    def get_llm(self) -> Optional[Ollama]:
        """
        Get the initialized LLM instance.
        
        Returns:
            Ollama LLM instance or None if initialization failed
        """
        return self.llm
    
    def is_available(self) -> bool:
        """
        Check if LLM is available.
        
        Returns:
            True if LLM is initialized and ready
        """
        return self.llm is not None
    
    @staticmethod
    def get_qa_prompt_template() -> PromptTemplate:
        """
        Get OPTIMIZED prompt template for fast, accurate question answering.
        
        Returns:
            PromptTemplate for RAG QA (optimized for speed and quality)
        """
        # Shorter, more direct prompt for faster processing
        template = """You are an academic assistant. Answer based ONLY on the context provided.

Context:
{context}

Question: {question}

Instructions:
- Answer directly and concisely
- Use only information from the context
- If insufficient information, say: "Not enough information in documents"
- Be clear and professional

Answer:"""
        
        return PromptTemplate(
            template=template,
            input_variables=["context", "question"]
        )
    
    @staticmethod
    def get_condense_question_prompt() -> PromptTemplate:
        """
        Get prompt template for condensing follow-up questions.
        
        Returns:
            PromptTemplate for question condensing
        """
        template = """Given the conversation and a follow up question, rephrase it as a standalone question.

Chat History:
{chat_history}

Follow Up: {question}

Standalone Question:"""
        
        return PromptTemplate(
            template=template,
            input_variables=["chat_history", "question"]
        )


def test_ollama_connection(model_name: str = "phi3") -> bool:
    """
    Test connection to Ollama server.
    
    Args:
        model_name: Name of the model to test
        
    Returns:
        True if connection successful
        """
    try:
        llm = Ollama(model=model_name)
        response = llm.invoke("Hi")
        return True
    except Exception:
        return False


if __name__ == "__main__":
    # Test the configuration
    config = LLMConfig()
    
    if config.is_available():
        print("✓ LLM ready (phi3 optimized)")
        if test_ollama_connection():
            print("✓ Connection successful")
    else:
        print("✗ LLM unavailable")
        print("Run: ollama pull phi3")
