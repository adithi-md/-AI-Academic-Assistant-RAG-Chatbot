"""
PDF document loader and text splitter - OPTIMIZED for speed.
Handles PDF loading and chunking with efficient settings.
"""

from typing import List, Dict
import PyPDF2
import os


class RecursiveCharacterTextSplitter:
    """Simple text splitter that doesn't require external dependencies."""
    
    def __init__(self, chunk_size: int = 400, chunk_overlap: int = 50, **kwargs):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
    
    def split_text(self, text: str) -> List[str]:
        """Split text into chunks."""
        chunks = []
        start = 0
        text_len = len(text)
        
        while start < text_len:
            end = start + self.chunk_size
            chunk = text[start:end]
            
            # Try to break at sentence or word boundary
            if end < text_len:
                # Look for sentence end
                last_period = chunk.rfind('.')
                last_newline = chunk.rfind('\n')
                last_space = chunk.rfind(' ')
                
                break_point = max(last_period, last_newline, last_space)
                if break_point > self.chunk_size // 2:  # Only if reasonable
                    chunk = chunk[:break_point + 1]
                    end = start + len(chunk)
            
            chunks.append(chunk.strip())
            start = end - self.chunk_overlap
        
        return [c for c in chunks if c]  # Remove empty chunks


class PDFLoader:
    """
    PDF document loader - OPTIMIZED for speed.
    Loads PDFs and splits into smaller chunks for efficient retrieval.
    """
    
    def __init__(self, 
                 chunk_size: int = 400,      # OPTIMIZED: Reduced from 1000
                 chunk_overlap: int = 50):   # OPTIMIZED: Reduced from 200
        """
        Initialize PDF loader with OPTIMIZED chunk settings.
        
        Args:
            chunk_size: Size of text chunks (OPTIMIZED: 400 for speed)
            chunk_overlap: Overlap between chunks (OPTIMIZED: 50 for speed)
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )
    
    def load_pdf(self, filepath: str) -> str:
        """
        Extract text content from a PDF file - OPTIMIZED.
        
        Args:
            filepath: Path to the PDF file
            
        Returns:
            Extracted text content
        """
        text = ""
        
        try:
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                # Extract text from all pages (optimized loop)
                for page in pdf_reader.pages:
                    page_text = page.extract_text()
                    if page_text:
                        text += page_text + "\n"
        
        except Exception as e:
            raise Exception(f"Error loading PDF: {str(e)}")
        
        return text
    
    def load_and_split(self, filepath: str) -> List[Dict]:
        """
        Load PDF and split into chunks - OPTIMIZED.
        
        Args:
            filepath: Path to the PDF file
            
        Returns:
            List of document chunks with metadata
        """
        # Extract text
        text = self.load_pdf(filepath)
        
        # Split into chunks (optimized size)
        chunks = self.text_splitter.split_text(text)
        
        # Create document objects with metadata
        filename = os.path.basename(filepath)
        documents = []
        
        for i, chunk in enumerate(chunks):
            doc = {
                'content': chunk,
                'metadata': {
                    'source': filename,
                    'filepath': filepath,
                    'chunk_id': i,
                    'total_chunks': len(chunks)
                }
            }
            documents.append(doc)
        
        return documents
    
    def get_document_info(self, filepath: str) -> Dict:
        """
        Get basic information about a PDF document.
        
        Args:
            filepath: Path to the PDF file
            
        Returns:
            Dictionary with document information
        """
        try:
            with open(filepath, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                
                return {
                    'filename': os.path.basename(filepath),
                    'filepath': filepath,
                    'pages': len(pdf_reader.pages),
                    'size_bytes': os.path.getsize(filepath)
                }
        
        except Exception as e:
            return {
                'filename': os.path.basename(filepath),
                'error': str(e)
            }


# Test function
if __name__ == "__main__":
    loader = PDFLoader()
    print("PDF Loader initialized successfully!")
    print(f"Chunk size: {loader.chunk_size}")
    print(f"Chunk overlap: {loader.chunk_overlap}")
