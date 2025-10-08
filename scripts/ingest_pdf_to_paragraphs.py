#!/usr/bin/env python3
"""
PDF Paragraph Ingestion Script

Extracts text blocks from PDF documents and creates paragraph-level records
with unique identifiers for precise citation tracking.

Usage:
    python scripts/ingest_pdf_to_paragraphs.py data/source_pdfs/document.pdf

Output:
    Creates document.jsonl with paragraph records containing:
    - pdf: source filename
    - page: page number (1-indexed)
    - block: block index on page
    - pid: unique paragraph ID (SHA1 hash)
    - text: extracted text content
"""

import fitz  # PyMuPDF
import json
import hashlib
import sys
from pathlib import Path

def ingest_pdf_to_paragraphs(pdf_path: Path) -> list:
    """
    Extract paragraphs from PDF with unique identifiers.
    
    Args:
        pdf_path: Path to the PDF file
        
    Returns:
        List of paragraph records
    """
    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF file not found: {pdf_path}")
    
    doc = fitz.open(pdf_path)
    rows = []
    
    print(f"Processing {pdf_path.name}...")
    print(f"Pages: {len(doc)}")
    
    for pno in range(len(doc)):
        page = doc[pno]
        blocks = page.get_text("blocks")
        
        page_blocks = 0
        for bi, block in enumerate(blocks):
            # Extract text from block (index 4 contains the text)
            text = block[4].strip()
            
            # Skip short blocks (likely headers, page numbers, etc.)
            if len(text) < 40: 
                continue
            
            # Create unique paragraph ID using hash of key components
            pid_source = f"{pdf_path.name}:{pno}:{bi}:{text[:60]}"
            pid = hashlib.sha1(pid_source.encode()).hexdigest()
            
            # Create paragraph record
            paragraph_record = {
                "pdf": pdf_path.name,
                "page": pno + 1,  # 1-indexed page numbers
                "block": bi,
                "pid": pid,
                "text": text
            }
            
            rows.append(paragraph_record)
            page_blocks += 1
        
        if page_blocks > 0:
            print(f"  Page {pno + 1}: {page_blocks} text blocks")
    
    doc.close()
    return rows

def main():
    if len(sys.argv) != 2:
        print("Usage: python scripts/ingest_pdf_to_paragraphs.py <pdf_path>")
        print("Example: python scripts/ingest_pdf_to_paragraphs.py data/source_pdfs/calpers_benefit_factor_2_at_62.pdf")
        sys.exit(1)
    
    pdf_path = Path(sys.argv[1])
    
    try:
        # Extract paragraphs
        paragraphs = ingest_pdf_to_paragraphs(pdf_path)
        
        # Write to JSONL file
        output_path = pdf_path.with_suffix(".jsonl")
        with open(output_path, "w", encoding="utf-8") as f:
            for paragraph in paragraphs:
                f.write(json.dumps(paragraph) + "\n")
        
        print(f"\n✅ Success!")
        print(f"Extracted {len(paragraphs)} paragraphs")
        print(f"Output: {output_path}")
        
        # Show sample of extracted paragraphs
        if paragraphs:
            print("\n📄 Sample paragraphs:")
            for i, p in enumerate(paragraphs[:3]):
                print(f"  {i+1}. Page {p['page']}, Block {p['block']} (PID: {p['pid'][:8]}...)")
                print(f"     Text: {p['text'][:80]}{'...' if len(p['text']) > 80 else ''}")
    
    except Exception as e:
        print(f"❌ Error processing PDF: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()