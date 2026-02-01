"""Main entry point for the CV extraction demo application."""

import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from src.presentation.streamlit_app import main


if __name__ == "__main__":
    main()
