"""Unit tests for CV data entities."""

import pytest
from src.domain.entities import CVData, PersonalInfo, Education, WorkExperience, Skill


def test_personal_info_creation():
    """Test PersonalInfo entity creation."""
    personal_info = PersonalInfo(
        full_name="John Doe",
        email="john.doe@example.com",
        phone="+1234567890",
        location="New York, NY"
    )
    
    assert personal_info.full_name == "John Doe"
    assert personal_info.email == "john.doe@example.com"
    assert personal_info.phone == "+1234567890"
    assert personal_info.location == "New York, NY"


def test_education_creation():
    """Test Education entity creation."""
    education = Education(
        degree="Bachelor of Science",
        institution="MIT",
        field_of_study="Computer Science",
        start_date="2015",
        end_date="2019",
        gpa="3.8"
    )
    
    assert education.degree == "Bachelor of Science"
    assert education.institution == "MIT"
    assert education.field_of_study == "Computer Science"


def test_work_experience_creation():
    """Test WorkExperience entity creation."""
    work_exp = WorkExperience(
        job_title="Software Engineer",
        company="Tech Corp",
        location="San Francisco, CA",
        start_date="2019-06",
        end_date="Present",
        responsibilities=["Developed features", "Code reviews"]
    )
    
    assert work_exp.job_title == "Software Engineer"
    assert work_exp.company == "Tech Corp"
    assert len(work_exp.responsibilities) == 2


def test_skill_creation():
    """Test Skill entity creation."""
    skill = Skill(
        name="Python",
        category="Programming Language",
        proficiency="Advanced"
    )
    
    assert skill.name == "Python"
    assert skill.category == "Programming Language"
    assert skill.proficiency == "Advanced"


def test_cv_data_creation():
    """Test complete CVData entity creation."""
    cv_data = CVData(
        personal_info=PersonalInfo(
            full_name="Jane Smith",
            email="jane@example.com"
        ),
        education=[
            Education(
                degree="Master of Science",
                institution="Stanford University"
            )
        ],
        work_experience=[
            WorkExperience(
                job_title="Senior Developer",
                company="TechCo"
            )
        ],
        skills=[
            Skill(name="Python"),
            Skill(name="JavaScript")
        ]
    )
    
    assert cv_data.personal_info.full_name == "Jane Smith"
    assert len(cv_data.education) == 1
    assert len(cv_data.work_experience) == 1
    assert len(cv_data.skills) == 2


def test_cv_data_to_dict():
    """Test CVData to_dict method."""
    cv_data = CVData(
        personal_info=PersonalInfo(
            full_name="Test User",
            email="test@example.com"
        )
    )
    
    data_dict = cv_data.to_dict()
    
    assert isinstance(data_dict, dict)
    assert "personal_info" in data_dict
    assert data_dict["personal_info"]["full_name"] == "Test User"
