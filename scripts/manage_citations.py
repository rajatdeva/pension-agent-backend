#!/usr/bin/env python3
"""
Citation Management Script

Manages the relationship between plan rules and specific PDF paragraph citations.
Allows for precise tracking of where each rule is documented.

Usage:
    python scripts/manage_citations.py add CIT_BF_2_62 "2% at 62 benefit factor chart" sample_calpers_document.pdf 1 2
    python scripts/manage_citations.py search "benefit factor"
    python scripts/manage_citations.py list
"""

import json
import sys
from pathlib import Path
from typing import Dict, List, Optional

class CitationManager:
    def __init__(self, citations_file: Path = None, paragraphs_dir: Path = None):
        self.citations_file = citations_file or Path("data/plans/calpers/citations.jsonl")
        self.paragraphs_dir = paragraphs_dir or Path("data/source_pdfs")
        self.citations = self._load_citations()
        self.paragraph_index = self._build_paragraph_index()
    
    def _load_citations(self) -> Dict[str, dict]:
        """Load existing citations from JSONL file."""
        citations = {}
        if self.citations_file.exists():
            with open(self.citations_file, 'r') as f:
                for line in f:
                    citation = json.loads(line.strip())
                    citations[citation['id']] = citation
        return citations
    
    def _build_paragraph_index(self) -> Dict[str, list]:
        """Build index of all paragraphs from processed PDFs."""
        index = {}
        for jsonl_file in self.paragraphs_dir.glob("*.jsonl"):
            pdf_paragraphs = []
            with open(jsonl_file, 'r') as f:
                for line in f:
                    paragraph = json.loads(line.strip())
                    pdf_paragraphs.append(paragraph)
            index[jsonl_file.stem] = pdf_paragraphs
        return index
    
    def add_citation(self, citation_id: str, title: str, pdf_name: str, 
                    page_numbers: List[int], paragraph_ids: Optional[List[str]] = None,
                    url: Optional[str] = None, hash_value: Optional[str] = None):
        """Add or update a citation with paragraph-level precision."""
        
        citation = {
            "id": citation_id,
            "title": title,
            "source_pdf": f"source_pdfs/{pdf_name}",
            "pages": page_numbers
        }
        
        if paragraph_ids:
            citation["paragraph_ids"] = paragraph_ids
        
        if url:
            citation["url"] = url
            
        if hash_value:
            citation["hash"] = hash_value
        
        # Auto-detect relevant paragraphs if not provided
        if not paragraph_ids and pdf_name.replace('.pdf', '') in self.paragraph_index:
            detected_pids = self._find_relevant_paragraphs(pdf_name, page_numbers, title)
            if detected_pids:
                citation["auto_detected_paragraphs"] = detected_pids
        
        self.citations[citation_id] = citation
        print(f"✅ Added/updated citation: {citation_id}")
        
        if "auto_detected_paragraphs" in citation:
            print(f"   Auto-detected {len(citation['auto_detected_paragraphs'])} relevant paragraphs")
    
    def _find_relevant_paragraphs(self, pdf_name: str, page_numbers: List[int], 
                                 title: str) -> List[str]:
        """Auto-detect paragraphs relevant to a citation based on content."""
        pdf_key = pdf_name.replace('.pdf', '')
        if pdf_key not in self.paragraph_index:
            return []
        
        relevant_pids = []
        title_keywords = set(title.lower().split())
        
        for paragraph in self.paragraph_index[pdf_key]:
            # Check if paragraph is on relevant pages
            if paragraph['page'] in page_numbers:
                # Simple keyword matching (could be enhanced with NLP)
                text_words = set(paragraph['text'].lower().split())
                if len(title_keywords.intersection(text_words)) >= 2:
                    relevant_pids.append(paragraph['pid'])
        
        return relevant_pids
    
    def search_citations(self, query: str) -> List[dict]:
        """Search citations by title or content."""
        results = []
        query_lower = query.lower()
        
        for citation in self.citations.values():
            if (query_lower in citation['title'].lower() or 
                query_lower in citation.get('id', '').lower()):
                results.append(citation)
        
        return results
    
    def list_citations(self):
        """List all citations."""
        if not self.citations:
            print("No citations found.")
            return
        
        print(f"📋 Found {len(self.citations)} citations:")
        print("-" * 80)
        
        for cit_id, citation in sorted(self.citations.items()):
            print(f"ID: {cit_id}")
            print(f"Title: {citation['title']}")
            print(f"Source: {citation['source_pdf']}")
            print(f"Pages: {citation['pages']}")
            
            if 'paragraph_ids' in citation:
                print(f"Paragraph IDs: {len(citation['paragraph_ids'])} specific paragraphs")
            elif 'auto_detected_paragraphs' in citation:
                print(f"Auto-detected: {len(citation['auto_detected_paragraphs'])} paragraphs")
            
            print()
    
    def save(self):
        """Save citations back to JSONL file."""
        with open(self.citations_file, 'w') as f:
            for citation in self.citations.values():
                f.write(json.dumps(citation) + '\n')
        print(f"💾 Saved {len(self.citations)} citations to {self.citations_file}")

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python scripts/manage_citations.py add <id> <title> <pdf_name> <page1> [page2...]")
        print("  python scripts/manage_citations.py search <query>")
        print("  python scripts/manage_citations.py list")
        print("")
        print("Examples:")
        print("  python scripts/manage_citations.py add CIT_BF_2_62 'Benefit factor chart' sample_calpers_document.pdf 1")
        print("  python scripts/manage_citations.py search 'benefit factor'")
        sys.exit(1)
    
    command = sys.argv[1]
    manager = CitationManager()
    
    if command == "add":
        if len(sys.argv) < 6:
            print("Error: add command requires: <id> <title> <pdf_name> <page1> [page2...]")
            sys.exit(1)
        
        citation_id = sys.argv[2]
        title = sys.argv[3]
        pdf_name = sys.argv[4]
        pages = [int(p) for p in sys.argv[5:]]
        
        manager.add_citation(citation_id, title, pdf_name, pages)
        manager.save()
    
    elif command == "search":
        if len(sys.argv) < 3:
            print("Error: search command requires a query")
            sys.exit(1)
        
        query = sys.argv[2]
        results = manager.search_citations(query)
        
        if results:
            print(f"🔍 Found {len(results)} citations matching '{query}':")
            print("-" * 60)
            for citation in results:
                print(f"• {citation['id']}: {citation['title']}")
                print(f"  Source: {citation['source_pdf']} (pages {citation['pages']})")
        else:
            print(f"No citations found matching '{query}'")
    
    elif command == "list":
        manager.list_citations()
    
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)

if __name__ == "__main__":
    main()