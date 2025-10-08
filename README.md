# Document Processing API

A FastAPI application for processing documents with OCR and vector search capabilities.

## Features

- FastAPI web framework with automatic API documentation
- Document processing with OCR using Tesseract
- PDF processing with PyMuPDF and pdfminer.six
- Vector search capabilities with ChromaDB
- Data manipulation with Pandas
- Environment configuration with python-decouple

## Setup

### Prerequisites

- Python 3.9+
- Virtual environment (recommended)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd document-processing-app
   ```

2. Create and activate a virtual environment:
   ```bash
   uv venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   uv pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

## Usage

### Development Server

Start the development server:

```bash
python app/main.py
```

Or with uvicorn directly:

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:
- Application: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative API docs: http://localhost:8000/redoc

### Running Tests

```bash
pytest
```

## Project Structure

```
document-processing-app/
├── app/
│   ├── __init__.py
│   └── main.py              # FastAPI application
├── tests/                   # Test files
├── docs/                    # Documentation
├── static/                  # Static files
├── .env.example            # Environment variables template
├── .gitignore              # Git ignore rules
├── requirements.txt        # Python dependencies
└── README.md               # This file
```

## API Endpoints

- `GET /` - Root endpoint with welcome page
- `GET /health` - Health check endpoint
- `GET /docs` - Swagger/OpenAPI documentation
- `GET /redoc` - ReDoc API documentation

## Development

This project is set up for document processing with the following capabilities:

1. **OCR Processing**: Ready for integration with Tesseract OCR
2. **PDF Processing**: PyMuPDF and pdfminer.six for PDF manipulation
3. **Vector Search**: ChromaDB for semantic search capabilities
4. **Data Processing**: Pandas for data manipulation
5. **API Framework**: FastAPI with automatic documentation

## Environment Variables

Copy `.env.example` to `.env` and configure:

- `DEBUG`: Enable/disable debug mode
- `API_HOST`: API host (default: 0.0.0.0)
- `API_PORT`: API port (default: 8000)
- Add other configuration as needed

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license here]