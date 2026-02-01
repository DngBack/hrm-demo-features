"""Domain entities for CV data."""

from typing import Optional
from pydantic import BaseModel, Field


class PersonalInfo(BaseModel):
    """Personal information from CV."""
    
    full_name: str = Field(description="Full name of the candidate")
    email: Optional[str] = Field(None, description="Email address")
    phone: Optional[str] = Field(None, description="Phone number")
    location: Optional[str] = Field(None, description="Current location/address")
    linkedin: Optional[str] = Field(None, description="LinkedIn profile URL")
    summary: Optional[str] = Field(None, description="Professional summary or objective")


class Education(BaseModel):
    """Education entry."""
    
    degree: str = Field(description="Degree or qualification")
    institution: str = Field(description="School/University name")
    field_of_study: Optional[str] = Field(None, description="Major or field of study")
    start_date: Optional[str] = Field(None, description="Start date")
    end_date: Optional[str] = Field(None, description="End date or 'Present'")
    gpa: Optional[str] = Field(None, description="GPA or grade")


class WorkExperience(BaseModel):
    """Work experience entry."""
    
    job_title: str = Field(description="Job title or position")
    company: str = Field(description="Company name")
    location: Optional[str] = Field(None, description="Job location")
    start_date: Optional[str] = Field(None, description="Start date")
    end_date: Optional[str] = Field(None, description="End date or 'Present'")
    responsibilities: Optional[list[str]] = Field(None, description="Key responsibilities and achievements")


class Skill(BaseModel):
    """Skill entry."""
    
    name: str = Field(description="Skill name")
    category: Optional[str] = Field(None, description="Skill category (e.g., Programming, Language, Soft Skills)")
    proficiency: Optional[str] = Field(None, description="Proficiency level")


class CVData(BaseModel):
    """Complete CV data structure."""
    
    personal_info: PersonalInfo
    education: list[Education] = Field(default_factory=list)
    work_experience: list[WorkExperience] = Field(default_factory=list)
    skills: list[Skill] = Field(default_factory=list)
    certifications: Optional[list[str]] = Field(None, description="Professional certifications")
    languages: Optional[list[str]] = Field(None, description="Languages spoken")
    
    def to_dict(self) -> dict:
        """Convert to dictionary for easy display."""
        return self.model_dump()
