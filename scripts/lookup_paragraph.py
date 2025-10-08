#!/usr/bin/env python3
"""
Paragraph Lookup Utility

Look up specific paragraphs by their PID to verify citation accuracy.

Usage:
    python scripts/lookup_paragraph.py <PID>
    python scripts/lookup_paragraph.py --citation <CITATION_ID>
"""

import json
import sys
from pathlib import Path
from typing import Dict, List, Optional

class ParagraphLookup:
    def __init__(self):
        self.source_pdfs_dir = Path("data/source_pdfs")
        self.citations_file = Path("data/plans/calpers/citations.jsonl")
        self.paragraphs = self._load_all_paragraphs()
        self.citations = self._load_citations()
    
    def _load_all_paragraphs(self) -> Dict[str, dict]:
        """Load all paragraphs indexed by PID."""
        paragraphs = {}
        for jsonl_file in self.source_pdfs_dir.glob("*.jsonl"):
            with open(jsonl_file, 'r') as f:
                for line in f:
                    paragraph = json.loads(line.strip())
                    paragraphs[paragraph['pid']] = paragraph
        return paragraphs
    
    def _load_citations(self) -> Dict[str, dict]:
        """Load citations."""
        citations = {}
        if self.citations_file.exists():
            with open(self.citations_file, 'r') as f:
                for line in f:
                    citation = json.loads(line.strip())
                    citations[citation['id']] = citation
        return citations
    
    def lookup_by_pid(self, pid: str) -> Optional[dict]:
        """Look up a paragraph by its PID."""
        return self.paragraphs.get(pid)
    
    def show_paragraph(self, pid: str):
        """Show detailed information about a paragraph."""
        paragraph = self.lookup_by_pid(pid)
        if not paragraph:
            print(f"❌ Paragraph not found: {pid}")
            return
        
        print(f"📄 Paragraph Details:")
        print(f"   PID: {paragraph['pid']}")
        print(f"   PDF: {paragraph['pdf']}")
        print(f"   Page: {paragraph['page']}")
        print(f"   Block: {paragraph['block']}")
        print(f"   Text Length: {len(paragraph['text'])} characters")
        print()
        print("📝 Text Content:")
        print("-" * 60)
        print(paragraph['text'])
        print("-" * 60)
    
    def show_citation_paragraphs(self, citation_id: str):
        """Show all paragraphs referenced by a citation."""
        if citation_id not in self.citations:
            print(f"❌ Citation not found: {citation_id}")
            return
        
        citation = self.citations[citation_id]
        print(f"📋 Citation: {citation_id}")
        print(f"   Title: {citation['title']}")
        print(f"   Original Source: {citation.get('source_pdf', 'N/A')}")
        
        if 'enhanced_source' not in citation:
            print("   ⚠️ No paragraph-level enhancement found")
            return
        
        enhanced = citation['enhanced_source']
        print(f"   Enhanced Source: {enhanced['pdf']}")
        print(f"   Enhancement Notes: {enhanced['enhancement_notes']}")
        print(f"   Paragraph Count: {len(enhanced['paragraph_ids'])}")
        print()
        
        for i, pid in enumerate(enhanced['paragraph_ids'], 1):
            paragraph = self.lookup_by_pid(pid)
            if paragraph:
                print(f"📄 Paragraph {i}/{len(enhanced['paragraph_ids'])}")
                print(f"   PID: {pid}")
                print(f"   Location: Page {paragraph['page']}, Block {paragraph['block']}")
                print(f"   Text: {paragraph['text'][:150]}{'...' if len(paragraph['text']) > 150 else ''}")
                print()
            else:
                print(f"❌ Paragraph {i} not found: {pid}")
                print()

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python scripts/lookup_paragraph.py <PID>")
        print("  python scripts/lookup_paragraph.py --citation <CITATION_ID>")
        print("")
        print("Examples:")
        print("  python scripts/lookup_paragraph.py 2fd1d3e6d9dbfde14ef14e3e58c6951b5956bf48")
        print("  python scripts/lookup_paragraph.py --citation CIT_BF_2_62")
        sys.exit(1)
    
    lookup = ParagraphLookup()
    
    if sys.argv[1] == "--citation":
        if len(sys.argv) < 3:
            print("Error: --citation requires a citation ID")
            sys.exit(1)
        citation_id = sys.argv[2]
        lookup.show_citation_paragraphs(citation_id)
    else:
        pid = sys.argv[1]
        lookup.show_paragraph(pid)

if __name__ == "__main__":
    main()