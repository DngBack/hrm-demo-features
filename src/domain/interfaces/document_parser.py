"""Interface for document parsing."""

from abc import ABC, abstractmethod


class DocumentParser(ABC):
    """Abstract interface for document parsing."""
    
    @abstractmethod
    def parse(self, file_path: str) -> str:
        """
        Parse document and extract text.
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Extracted text content
        """
        pass
    
    @abstractmethod
    def supports_file_type(self, file_path: str) -> bool:
        """
        Check if parser supports the file type.
        
        Args:
            file_path: Path to the document file
            
        Returns:
            True if file type is supported
        """
        pass
