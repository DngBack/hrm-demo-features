"""Interface for LLM service."""

from abc import ABC, abstractmethod
from ..entities.cv_data import CVData


class LLMService(ABC):
    """Abstract interface for LLM service."""
    
    @abstractmethod
    def extract_cv_data(self, text: str) -> CVData:
        """
        Extract structured CV data from text.
        
        Args:
            text: Raw text from CV document
            
        Returns:
            Structured CVData object
        """
        pass
