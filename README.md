# CV Extraction Demo

A clean architecture demo application that uses LLM (via LiteLLM) to extract structured information from CV documents. Built with Streamlit for an intuitive user interface.


## Prerequisites

- Python 3.13+
- UV package manager
- LiteLLM endpoint and API key

## Installation

1. **Clone the repository** (if not already done)

2. **Install dependencies using UV**:
   ```bash
   uv sync
   ```

3. **Configure environment variables**:
   ```bash
   cp .env.example .env
   ```

4. **Edit `.env` file** with your LiteLLM credentials:
   ```env
   LITELLM_API_BASE=https://your-endpoint.com/v1
   LITELLM_API_KEY=your-api-key-here
   LITELLM_MODEL=gpt-3.5-turbo
   ```

## Usage

### Running the Application

Start the Streamlit app:

```bash
uv run streamlit run main.py
```

Or using Python directly:

```bash
uv run python -m streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`

### Using the Application

1. Upload a CV document (PDF, DOCX, or TXT)
2. Click "Extract CV Data" button
3. View the structured results in organized tables
4. Download the extracted data as JSON if needed

## Extracted Data Structure

The application extracts the following information:

- **Personal Information**: Name, email, phone, location, LinkedIn, summary
- **Education**: Degrees, institutions, fields of study, dates, GPA
- **Work Experience**: Job titles, companies, locations, dates, responsibilities
- **Skills**: Skill names, categories, proficiency levels
- **Certifications**: Professional certifications
- **Languages**: Languages spoken
