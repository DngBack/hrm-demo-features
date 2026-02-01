"""Streamlit frontend for CV extraction."""

import os
import tempfile
from pathlib import Path
import streamlit as st
import pandas as pd
from dotenv import load_dotenv

from ..infrastructure import LiteLLMService, DocumentParserImpl
from ..use_cases import ExtractCVUseCase
from ..domain.entities.cv_data import CVData


# Load environment variables
load_dotenv()


def init_services():
    """Initialize services with configuration from environment variables."""
    api_base = os.getenv("LITELLM_API_BASE")
    api_key = os.getenv("LITELLM_API_KEY")
    model = os.getenv("LITELLM_MODEL", "gpt-3.5-turbo")
    temperature_str = os.getenv("LITELLM_TEMPERATURE")
    temperature = float(temperature_str) if temperature_str else None
    
    if not api_base or not api_key:
        st.error("❌ Missing LiteLLM configuration. Please set LITELLM_API_BASE and LITELLM_API_KEY in .env file")
        st.stop()
    
    llm_service = LiteLLMService(
        api_base=api_base,
        api_key=api_key,
        model=model,
        temperature=temperature
    )
    document_parser = DocumentParserImpl()
    
    return ExtractCVUseCase(llm_service, document_parser)


def display_cv_data(cv_data: CVData):
    """Display extracted CV data in a structured format."""
    
    # Personal Information
    st.subheader("👤 Personal Information")
    personal_df = pd.DataFrame([{
        "Field": k.replace("_", " ").title(),
        "Value": v or "N/A"
    } for k, v in cv_data.personal_info.model_dump().items()])
    st.dataframe(personal_df, use_container_width=True, hide_index=True)
    
    # Education
    if cv_data.education:
        st.subheader("🎓 Education")
        education_data = []
        for edu in cv_data.education:
            education_data.append({
                "Degree": edu.degree,
                "Institution": edu.institution,
                "Field of Study": edu.field_of_study or "N/A",
                "Period": f"{edu.start_date or 'N/A'} - {edu.end_date or 'N/A'}",
                "GPA": edu.gpa or "N/A"
            })
        education_df = pd.DataFrame(education_data)
        st.dataframe(education_df, use_container_width=True, hide_index=True)
    
    # Work Experience
    if cv_data.work_experience:
        st.subheader("💼 Work Experience")
        for i, exp in enumerate(cv_data.work_experience, 1):
            with st.expander(f"{exp.job_title} at {exp.company}", expanded=True):
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Location:** {exp.location or 'N/A'}")
                with col2:
                    st.write(f"**Period:** {exp.start_date or 'N/A'} - {exp.end_date or 'N/A'}")
                
                if exp.responsibilities:
                    st.write("**Responsibilities:**")
                    for resp in exp.responsibilities:
                        st.write(f"• {resp}")
    
    # Skills
    if cv_data.skills:
        st.subheader("🔧 Skills")
        skills_data = []
        for skill in cv_data.skills:
            skills_data.append({
                "Skill": skill.name,
                "Category": skill.category or "N/A",
                "Proficiency": skill.proficiency or "N/A"
            })
        skills_df = pd.DataFrame(skills_data)
        st.dataframe(skills_df, use_container_width=True, hide_index=True)
    
    # Certifications
    if cv_data.certifications:
        st.subheader("📜 Certifications")
        cert_df = pd.DataFrame({"Certification": cv_data.certifications})
        st.dataframe(cert_df, use_container_width=True, hide_index=True)
    
    # Languages
    if cv_data.languages:
        st.subheader("🌐 Languages")
        lang_df = pd.DataFrame({"Language": cv_data.languages})
        st.dataframe(lang_df, use_container_width=True, hide_index=True)


def main():
    """Main Streamlit application."""
    
    st.set_page_config(
        page_title="CV Extraction Demo",
        page_icon="📄",
        layout="wide"
    )
    
    st.title("📄 CV Extraction Demo")
    st.markdown("Upload a CV document (PDF, DOCX, TXT) to extract structured information using AI")
    
    # Initialize services
    try:
        extract_cv = init_services()
    except Exception as e:
        st.error(f"Failed to initialize services: {str(e)}")
        return
    
    # File uploader
    uploaded_file = st.file_uploader(
        "Upload CV Document",
        type=["pdf", "docx", "txt", "doc"],
        help="Supported formats: PDF, DOCX, TXT"
    )
    
    if uploaded_file is not None:
        # Display file info
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("File Name", uploaded_file.name)
        with col2:
            st.metric("File Size", f"{uploaded_file.size / 1024:.2f} KB")
        with col3:
            st.metric("File Type", uploaded_file.type)
        
        # Extract button
        if st.button("🚀 Extract CV Data", type="primary", use_container_width=True):
            with st.spinner("Extracting CV data... This may take a few moments."):
                try:
                    # Save uploaded file temporarily
                    with tempfile.NamedTemporaryFile(delete=False, suffix=Path(uploaded_file.name).suffix) as tmp_file:
                        tmp_file.write(uploaded_file.getvalue())
                        tmp_file_path = tmp_file.name
                    
                    # Extract CV data
                    cv_data = extract_cv.execute(tmp_file_path)
                    
                    # Clean up temporary file
                    os.unlink(tmp_file_path)
                    
                    # Display success message
                    st.success("✅ CV data extracted successfully!")
                    
                    # Display extracted data
                    st.markdown("---")
                    display_cv_data(cv_data)
                    
                    # Download option
                    st.markdown("---")
                    st.subheader("💾 Export Data")
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        # JSON export
                        json_str = cv_data.model_dump_json(indent=2)
                        st.download_button(
                            label="Download as JSON",
                            data=json_str,
                            file_name=f"{Path(uploaded_file.name).stem}_extracted.json",
                            mime="application/json"
                        )
                    
                except ValueError as e:
                    st.error(f"❌ Validation Error: {str(e)}")
                except Exception as e:
                    st.error(f"❌ Extraction Failed: {str(e)}")
                    st.info("Please check your LiteLLM configuration and try again.")
    
    # Sidebar with information
    with st.sidebar:
        st.header("ℹ️ About")
        st.markdown("""
        This demo application uses:
        - **LiteLLM** for AI-powered extraction
        - **Streamlit** for the web interface
        - **Clean Architecture** for maintainability
        
        ### Supported Formats
        - PDF (.pdf)
        - Word Documents (.docx, .doc)
        - Text Files (.txt)
        
        ### How to Use
        1. Upload a CV document
        2. Click "Extract CV Data"
        3. View the structured results
        4. Download as JSON if needed
        """)
        
        st.header("⚙️ Configuration")
        st.info(f"Model: {os.getenv('LITELLM_MODEL', 'gpt-3.5-turbo')}")


if __name__ == "__main__":
    main()
