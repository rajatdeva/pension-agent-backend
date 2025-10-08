# WARP.md

This file provides guidance to WARP (warp.dev) when working with code in this repository.

## Project Overview

This is a FastAPI-based document processing application that provides OCR and vector search capabilities. The application is designed to handle document processing workflows with plans for integration of Tesseract OCR, PDF processing via PyMuPDF/pdfminer.six, and semantic search using ChromaDB.

## Development Commands

### Environment Setup
```bash
# Create virtual environment with Python 3.11 (using uv)
uv venv --python /opt/homebrew/bin/python3.11
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
```

### Running the Application
```bash
# Start development server (method 1)
python app/main.py

# Start development server with uvicorn (method 2 - recommended)
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# The API will be available at:
# - Application: http://localhost:8000
# - API Documentation: http://localhost:8000/docs
# - Alternative API docs: http://localhost:8000/redoc
```

### Testing
```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_main.py

# Run tests with verbose output
pytest -v

# Run tests with coverage
pytest --cov=app
```

## Architecture

### Application Structure
- **FastAPI Framework**: Modern async web framework with automatic OpenAPI documentation
- **Document Processing Stack**: Ready for integration with Tesseract OCR, PyMuPDF, and pdfminer.six
- **Vector Database**: ChromaDB integration planned for semantic search capabilities
- **Data Processing**: Pandas for data manipulation tasks

### Key Components
- `app/main.py`: Core FastAPI application with basic health and documentation endpoints
- `tests/`: Test suite using pytest and FastAPI TestClient
- Static file serving capability built-in for frontend assets

### Technology Stack
- **Web Framework**: FastAPI 0.118.0 with Pydantic v2 for data validation
- **ASGI Server**: Uvicorn 0.37.0 for development and production serving
- **PDF Processing**: PyMuPDF 1.26.4 and pdfminer.six 20250506
- **Vector Search**: ChromaDB 0.5.* for semantic search capabilities
- **Data Processing**: Pandas 2.3.3 for structured data manipulation
- **Configuration**: python-decouple for environment-based configuration

### Environment Configuration
The application uses environment variables for configuration:
- `DEBUG`: Toggle debug mode
- `API_HOST`/`API_PORT`: Server binding configuration (default: 0.0.0.0:8000)
- `CHROMA_PERSIST_DIRECTORY`: ChromaDB storage location
- `TESSERACT_CMD`: Path to Tesseract OCR executable

### Development Patterns
- Async/await pattern throughout the application
- FastAPI's automatic OpenAPI/Swagger documentation generation
- HTML responses for user-facing endpoints
- JSON responses for API endpoints
- Static file serving for frontend assets

### Planned Capabilities
Based on dependencies and documentation, this application is architected to support:
1. **OCR Processing**: Document text extraction using Tesseract
2. **PDF Processing**: Comprehensive PDF handling and content extraction
3. **Vector Search**: Semantic search and document similarity matching
4. **Data Processing**: Structured data manipulation and analysis

The current implementation provides the foundation endpoints with plans for expanding into document processing workflows.