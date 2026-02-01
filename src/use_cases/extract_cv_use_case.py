"""Use case for extracting CV data from documents."""

from ..domain.interfaces.llm_service import LLMService
from ..domain.interfaces.document_parser import DocumentParser
from ..domain.entities.cv_data import CVData


class ExtractCVUseCase:
    """Use case for extracting structured data from CV documents."""
    
    def __init__(
        self,
        llm_service: LLMService,
        document_parser: DocumentParser
    ):
        """
        Initialize the use case with required services.
        
        Args:
            llm_service: Service for LLM-based extraction
            document_parser: Service for parsing documents
        """
        self.llm_service = llm_service
        self.document_parser = document_parser
    
    def execute(self, file_path: str) -> CVData:
        """
        Extract CV data from a document file.
        
        Args:
            file_path: Path to the CV document
            
        Returns:
            Structured CVData object
            
        Raises:
            ValueError: If file type is not supported
            Exception: If parsing or extraction fails
        """
        # Validate file type
        if not self.document_parser.supports_file_type(file_path):
            raise ValueError(f"Unsupported file type: {file_path}")
        
        # Parse document to extract text
        text = self.document_parser.parse(file_path)
        
        if not text or len(text.strip()) == 0:
            raise ValueError("Document appears to be empty or could not be parsed")
        
        # Extract structured data using LLM
        cv_data = self.llm_service.extract_cv_data(text)
        
        return cv_data
