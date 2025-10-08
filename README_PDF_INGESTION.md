# PDF Ingestion and Citation Management

This document explains how to ingest official CalPERS PDFs and manage paragraph-level citations for precise source tracking.

## Overview

The PDF ingestion system provides:
- **Paragraph-level extraction** from official PDFs
- **Unique identifiers** (PIDs) for each text block
- **Citation management** with precise paragraph references
- **Auto-detection** of relevant paragraphs based on content

## Workflow

### 1. Place PDFs in Source Directory
```bash
# Place official CalPERS PDFs here:
data/source_pdfs/calpers_benefit_factor_2_at_62.pdf
data/source_pdfs/calpers_final_compensation.pdf
data/source_pdfs/calpers_cola.pdf
# etc.
```

### 2. Extract Paragraphs from PDFs
```bash
# Extract paragraphs with unique IDs
python scripts/ingest_pdf_to_paragraphs.py data/source_pdfs/calpers_benefit_factor_2_at_62.pdf

# This creates: data/source_pdfs/calpers_benefit_factor_2_at_62.jsonl
```

**Output format (JSONL):**
```json
{"pdf": "calpers_benefit_factor_2_at_62.pdf", "page": 2, "block": 3, "pid": "abc123...", "text": "Age factor table shows..."}
```

### 3. Manage Citations with Paragraph Precision
```bash
# Add citation with auto-detection of relevant paragraphs
python scripts/manage_citations.py add CIT_BF_2_62 "Benefit factor chart" calpers_benefit_factor_2_at_62.pdf 2

# Search citations
python scripts/manage_citations.py search "factor"

# List all citations
python scripts/manage_citations.py list
```

## File Structure

```
data/
├── source_pdfs/                    # Official PDF documents
│   ├── calpers_benefit_factor_2_at_62.pdf
│   ├── calpers_benefit_factor_2_at_62.jsonl   # Extracted paragraphs
│   └── sample_calpers_document.pdf
└── plans/calpers/
    └── citations.jsonl             # Enhanced citations with paragraph IDs

scripts/
├── ingest_pdf_to_paragraphs.py    # PDF → paragraph extraction
├── manage_citations.py            # Citation management
└── create_sample_calpers_pdf.py   # Testing utility
```

## Citation Format

**Basic Citation (existing):**
```json
{
  "id": "CIT_BF_2_62",
  "title": "CalPERS 2% at 62 factor chart",
  "source_pdf": "source_pdfs/calpers_benefit_factor_2_at_62.pdf",
  "pages": [2]
}
```

**Enhanced Citation (with paragraph IDs):**
```json
{
  "id": "CIT_BF_2_62_ENHANCED",
  "title": "2% at 62 benefit factor chart",
  "source_pdf": "source_pdfs/sample_calpers_document.pdf",
  "pages": [1],
  "auto_detected_paragraphs": [
    "2fd1d3e6d9dbfde14ef14e3e58c6951b5956bf48",
    "454a6aeb87752955ab5555663cb9f9cdcb762cc0"
  ]
}
```

## Paragraph Extraction Details

**What gets extracted:**
- Text blocks with 40+ characters (filters out headers, page numbers)
- Page number (1-indexed)
- Block index within page
- Unique SHA1 hash identifier (PID)
- Full text content

**PID Generation:**
```python
pid_source = f"{pdf_name}:{page_number}:{block_index}:{text[:60]}"
pid = hashlib.sha1(pid_source.encode()).hexdigest()
```

## Integration with Calculator Service

The calculator service can now reference specific paragraphs:

```python
# Instead of just: "citation_ids": ["CIT_BF_2_62"]
# Now possible: "citation_ids": ["CIT_BF_2_62"], "paragraph_ids": ["2fd1d3e6..."]
```

This enables:
- **Audit trails** to specific sentences/paragraphs
- **Compliance verification** with exact source locations
- **Automated evidence** gathering for rule changes
- **Precise documentation** of calculation sources

## Production Deployment

For v1 shipping:
1. ✅ Current citations work fine for basic compliance
2. 🔄 PDF ingestion ready for enhanced precision when needed
3. 🔄 Can upgrade existing citations to paragraph-level incrementally
4. 🔄 OCR/search capabilities can be built on this foundation

## Example Usage

```bash
# 1. Process official PDF
python scripts/ingest_pdf_to_paragraphs.py data/source_pdfs/official_calpers_doc.pdf

# 2. Create enhanced citation
python scripts/manage_citations.py add CIT_NEW_RULE "Sick leave 120 day rule" official_calpers_doc.pdf 3 4

# 3. Citation now includes auto-detected paragraph references
python scripts/manage_citations.py search "sick leave"
```

This provides the foundation for regulatory compliance, audit trails, and precise source documentation while maintaining backward compatibility with the existing v1 system.