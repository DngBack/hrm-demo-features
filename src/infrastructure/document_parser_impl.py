"""Document parser implementation supporting PDF, DOCX, and TXT."""

import os
from pathlib import Path
from typing import Optional
from pypdf import PdfReader
from docx import Document
from ..domain.interfaces.document_parser import DocumentParser


class DocumentParserImpl(DocumentParser):
    """Implementation of document parser for multiple file formats."""
    
    SUPPORTED_EXTENSIONS = {'.pdf', '.docx', '.txt', '.doc'}
    
    def parse(self, file_path: str) -> str:
        """
        Parse document and extract text.
        
        Args:
            file_path: Path to the document file
            
        Returns:
            Extracted text content
        """
        path = Path(file_path)
        extension = path.suffix.lower()
        
        if not self.supports_file_type(file_path):
            raise ValueError(f"Unsupported file type: {extension}")
        
        if extension == '.pdf':
            return self._parse_pdf(file_path)
        elif extension in {'.docx', '.doc'}:
            return self._parse_docx(file_path)
        elif extension == '.txt':
            return self._parse_txt(file_path)
        else:
            raise ValueError(f"Unsupported file type: {extension}")
    
    def supports_file_type(self, file_path: str) -> bool:
        """
        Check if parser supports the file type.
        
        Args:
            file_path: Path to the document file
            
        Returns:
            True if file type is supported
        """
        extension = Path(file_path).suffix.lower()
        return extension in self.SUPPORTED_EXTENSIONS
    
    def _parse_pdf(self, file_path: str) -> str:
        """Extract text from PDF file."""
        try:
            reader = PdfReader(file_path)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            return text.strip()
        except Exception as e:
            raise Exception(f"Failed to parse PDF: {str(e)}")
    
    def _parse_docx(self, file_path: str) -> str:
        """Extract text from DOCX file."""
        try:
            doc = Document(file_path)
            text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
            return text.strip()
        except Exception as e:
            raise Exception(f"Failed to parse DOCX: {str(e)}")
    
    def _parse_txt(self, file_path: str) -> str:
        """Extract text from TXT file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read().strip()
        except Exception as e:
            raise Exception(f"Failed to parse TXT: {str(e)}")
