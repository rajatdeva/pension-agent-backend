# Document Processing App - Directory Structure

## 📁 Aligned Pension Layout

The repository has been restructured to provide a clean separation between the document processing application and the pension calculation system.

```
document-processing-app/
├── app/                          # Original FastAPI document processing app
│   ├── __init__.py
│   └── main.py                   # FastAPI web server
├── 
├── pension/                      # 🆕 Clean pension calculation library
│   ├── __init__.py              # Exports: age_factor_2_at_62, annual_unmodified
│   └── calpers.py               # CalPERS calculation functions
├── 
├── services/                     # Microservices architecture
│   └── calculator/              # Pension calculator service
│       ├── main.py              # FastAPI calculator service
│       ├── enhanced_citations.py
│       ├── test_calculator.py
│       ├── test_enhanced_citations.py
│       ├── test_sample.py
│       ├── sample_request.json
│       ├── requirements.txt
│       └── start.sh
├── 
├── data/                        # Data files and sources
│   ├── plans/calpers/          # CalPERS plan specifications
│   │   ├── plan_spec_v1.json   # Plan definition
│   │   ├── bf_2_at_62.csv      # Benefit factor table
│   │   └── citations.jsonl     # Enhanced citations with PIDs
│   └── source_pdfs/            # Original PDF documents
│       ├── sample_calpers_document.pdf
│       └── sample_calpers_document.jsonl
├── 
├── scripts/                     # Utility scripts
│   ├── ingest_pdf_to_paragraphs.py    # PDF → paragraph extraction
│   ├── enhance_citations_with_pids.py  # Citation enhancement
│   ├── lookup_paragraph.py             # Paragraph verification
│   ├── manage_citations.py             # Citation management
│   └── create_sample_calpers_pdf.py    # Test data generator
├── 
├── tests/                       # Test suite
│   └── unit/                   # Unit tests
│       ├── test_calpers_age_factors.py      # Golden test #1
│       └── test_formula_and_sick_leave.py   # Golden test #2
├── 
├── docs/                        # Documentation
├── static/                      # Static web assets
├── .venv/                      # Python 3.11 virtual environment
├── requirements.txt            # Python dependencies
├── WARP.md                    # Development guide
├── README.md                  # Project overview
├── README_PDF_INGESTION.md   # PDF ingestion guide
└── ENHANCED_CITATIONS_SUMMARY.md  # Citation system summary
```

## 🏗️ Architecture Benefits

### **1. Clean Separation of Concerns**
- **`app/`**: Document processing web application
- **`pension/`**: Pure calculation library (no web dependencies)
- **`services/`**: Microservices (calculator service)
- **`data/`**: Data files and sources
- **`scripts/`**: Utility scripts and tools

### **2. Pension Library (`pension/`)**
```python
# Clean, importable library
from pension import age_factor_2_at_62, annual_unmodified
from decimal import Decimal

factor = age_factor_2_at_62(Decimal('62.0'))  # 0.02000
benefit = annual_unmodified(factor, Decimal('80000'), Decimal('25.0'))
```

### **3. Microservices Architecture**
- **Calculator Service**: Standalone FastAPI service on port 8001
- **Document App**: Main FastAPI application on port 8000
- **Independent Deployment**: Services can be deployed separately

### **4. Data Organization**
- **Plan Specifications**: JSON definitions in `data/plans/`
- **Source Documents**: PDFs and extracted content in `data/source_pdfs/`
- **Benefit Tables**: CSV data files for calculations

## 🧪 Testing Status

### **Golden Tests (12/12 Passing)**
- **Location**: `tests/unit/`
- **Import**: Uses clean `from pension.calpers import ...`
- **Coverage**: Age factors, benefit formulas, sick leave rules

### **Calculator Service Tests**
- **Location**: `services/calculator/`
- **Status**: All tests passing with sample calculations
- **Integration**: Full end-to-end pension calculation pipeline

## 🚀 Development Workflow

### **Environment Setup**
```bash
# Python 3.11 with uv
uv venv --python /opt/homebrew/bin/python3.11
source .venv/bin/activate
uv pip install -r requirements.txt
```

### **Run Tests**
```bash
pytest tests/unit/ -v                    # Unit tests
python services/calculator/test_*.py     # Service tests
```

### **Start Services**
```bash
# Document processing app (port 8000)
python app/main.py

# Calculator service (port 8001)  
./services/calculator/start.sh
```

### **Data Management**
```bash
# PDF ingestion
python scripts/ingest_pdf_to_paragraphs.py data/source_pdfs/document.pdf

# Citation enhancement
python scripts/enhance_citations_with_pids.py

# Paragraph lookup
python scripts/lookup_paragraph.py --citation CIT_BF_2_62
```

## ✅ Migration Complete

The repository now follows a clean, scalable architecture with:
- ✅ **Separated concerns**: Document processing vs pension calculations
- ✅ **Clean library**: `pension/` module with pure functions
- ✅ **Microservices**: Independent calculator service
- ✅ **Data organization**: Structured plan specs and sources
- ✅ **Testing**: All golden tests passing with new structure
- ✅ **Backward compatibility**: All existing functionality preserved

The system is production-ready with enhanced maintainability and scalability! 🎯