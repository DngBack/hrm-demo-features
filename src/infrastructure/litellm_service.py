"""LiteLLM implementation of LLM service."""

import json
from typing import Optional
from litellm import completion
from ..domain.interfaces.llm_service import LLMService
from ..domain.entities.cv_data import CVData


class LiteLLMService(LLMService):
    """LiteLLM implementation for CV extraction."""
    
    def __init__(
        self,
        api_base: str,
        api_key: str,
        model: str = "gpt-3.5-turbo",
        temperature: Optional[float] = None
    ):
        """
        Initialize LiteLLM service.
        
        Args:
            api_base: Base URL for the LLM endpoint
            api_key: API key for authentication
            model: Model name to use
            temperature: Temperature for generation (lower = more deterministic).
                        If None, will use model-appropriate defaults.
        """
        self.api_base = api_base
        self.api_key = api_key
        self.model = model
        
        # Set appropriate temperature based on model
        if temperature is not None:
            self.temperature = temperature
        elif "gpt-5" in model.lower():
            # GPT-5 models only support temperature=1
            self.temperature = 1.0
        else:
            # Default for other models
            self.temperature = 0.1
    
    def extract_cv_data(self, text: str) -> CVData:
        """
        Extract structured CV data from text using LiteLLM.
        
        Args:
            text: Raw text from CV document
            
        Returns:
            Structured CVData object
        """
        system_prompt = """You are an expert CV parser. Extract structured information from the CV text provided.
Return the data in valid JSON format following this exact schema:

{
  "personal_info": {
    "full_name": "string",
    "email": "string or null",
    "phone": "string or null",
    "location": "string or null",
    "linkedin": "string or null",
    "summary": "string or null"
  },
  "education": [
    {
      "degree": "string",
      "institution": "string",
      "field_of_study": "string or null",
      "start_date": "string or null",
      "end_date": "string or null",
      "gpa": "string or null"
    }
  ],
  "work_experience": [
    {
      "job_title": "string",
      "company": "string",
      "location": "string or null",
      "start_date": "string or null",
      "end_date": "string or null",
      "responsibilities": ["string"] or null
    }
  ],
  "skills": [
    {
      "name": "string",
      "category": "string or null",
      "proficiency": "string or null"
    }
  ],
  "certifications": ["string"] or null,
  "languages": ["string"] or null
}

Extract all available information. If a field is not found, use null. Be thorough and accurate."""

        user_prompt = f"Parse this CV and return structured JSON data:\n\n{text}"
        
        try:
            # Prepare completion parameters
            completion_params = {
                "model": self.model,
                "api_base": self.api_base,
                "api_key": self.api_key,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                "temperature": self.temperature,
            }
            
            # Add response_format for models that support it
            # GPT-5 models may have different requirements
            if not "gpt-5" in self.model.lower():
                completion_params["response_format"] = {"type": "json_object"}
            
            response = completion(**completion_params)
            
            content = response.choices[0].message.content
            data = json.loads(content)
            
            return CVData(**data)
            
        except Exception as e:
            raise Exception(f"Failed to extract CV data: {str(e)}")
