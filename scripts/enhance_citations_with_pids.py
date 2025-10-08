#!/usr/bin/env python3
"""
Enhance Citations with Paragraph IDs

This script updates existing citations in citations.jsonl with specific paragraph IDs (PIDs)
from the ingested PDFs, providing precise source tracking for each rule.

Usage:
    python scripts/enhance_citations_with_pids.py
"""

import json
import re
from pathlib import Path
from typing import Dict, List, Set

class CitationEnhancer:
    def __init__(self):
        self.citations_file = Path("data/plans/calpers/citations.jsonl")
        self.source_pdfs_dir = Path("data/source_pdfs")
        self.citations = self._load_citations()
        self.paragraphs = self._load_all_paragraphs()
    
    def _load_citations(self) -> Dict[str, dict]:
        """Load existing citations from JSONL file."""
        citations = {}
        if self.citations_file.exists():
            with open(self.citations_file, 'r') as f:
                for line in f:
                    citation = json.loads(line.strip())
                    citations[citation['id']] = citation
        return citations
    
    def _load_all_paragraphs(self) -> Dict[str, List[dict]]:
        """Load all paragraphs from processed PDF JSONL files."""
        paragraphs = {}
        for jsonl_file in self.source_pdfs_dir.glob("*.jsonl"):
            pdf_name = jsonl_file.stem + ".pdf"
            pdf_paragraphs = []
            
            with open(jsonl_file, 'r') as f:
                for line in f:
                    paragraph = json.loads(line.strip())
                    pdf_paragraphs.append(paragraph)
            
            paragraphs[pdf_name] = pdf_paragraphs
            print(f"📄 Loaded {len(pdf_paragraphs)} paragraphs from {pdf_name}")
        
        return paragraphs
    
    def find_paragraphs_by_keywords(self, pdf_name: str, keywords: List[str], 
                                   pages: List[int] = None) -> List[str]:
        """Find paragraph IDs that contain specific keywords."""
        if pdf_name not in self.paragraphs:
            return []
        
        keywords_lower = [kw.lower() for kw in keywords]
        matching_pids = []
        
        for paragraph in self.paragraphs[pdf_name]:
            # Filter by page if specified
            if pages and paragraph['page'] not in pages:
                continue
            
            text_lower = paragraph['text'].lower()
            
            # Check if text contains any of the keywords
            matches = sum(1 for keyword in keywords_lower if keyword in text_lower)
            if matches > 0:
                matching_pids.append(paragraph['pid'])
                print(f"    ✓ Found match: Page {paragraph['page']}, Block {paragraph['block']}")
                print(f"      Text: {paragraph['text'][:100]}...")
                print(f"      PID: {paragraph['pid']}")
        
        return matching_pids
    
    def enhance_benefit_factor_citation(self):
        """Enhance CIT_BF_2_62 with specific paragraph IDs."""
        print("\n🔍 Enhancing Benefit Factor Citation (CIT_BF_2_62)")
        
        citation_id = "CIT_BF_2_62"
        if citation_id not in self.citations:
            print(f"   ❌ Citation {citation_id} not found")
            return
        
        # Look for benefit factor content in our sample PDF
        pdf_name = "sample_calpers_document.pdf"
        keywords = ["benefit factor", "age factor", "62", "2.000%", "2.500%", "chart"]
        pages = [1]  # Benefit factor content is on page 1
        
        pids = self.find_paragraphs_by_keywords(pdf_name, keywords, pages)
        
        if pids:
            # Update citation with specific paragraph IDs
            self.citations[citation_id]["enhanced_source"] = {
                "pdf": pdf_name,
                "paragraph_ids": pids,
                "enhancement_notes": "Specific paragraphs containing benefit factor chart and formulas"
            }
            print(f"   ✅ Enhanced with {len(pids)} paragraph IDs")
        else:
            print(f"   ❌ No matching paragraphs found")
    
    def enhance_cola_citation(self):
        """Enhance CIT_COLA_OVERVIEW with specific paragraph IDs."""
        print("\n🔍 Enhancing COLA Citation (CIT_COLA_OVERVIEW)")
        
        citation_id = "CIT_COLA_OVERVIEW"
        if citation_id not in self.citations:
            print(f"   ❌ Citation {citation_id} not found")
            return
        
        # Look for COLA content
        pdf_name = "sample_calpers_document.pdf"
        keywords = ["cola", "cost of living", "2.0%", "2%", "cpi", "pppa", "purchasing power"]
        pages = [3]  # COLA content is on page 3
        
        pids = self.find_paragraphs_by_keywords(pdf_name, keywords, pages)
        
        if pids:
            self.citations[citation_id]["enhanced_source"] = {
                "pdf": pdf_name,
                "paragraph_ids": pids,
                "enhancement_notes": "Specific paragraphs about COLA rules, caps, and PPPA floor"
            }
            print(f"   ✅ Enhanced with {len(pids)} paragraph IDs")
        else:
            print(f"   ❌ No matching paragraphs found")
    
    def enhance_sick_leave_citation(self):
        """Enhance CIT_SICKLEAVE_120 with specific paragraph IDs."""
        print("\n🔍 Enhancing Sick Leave Citation (CIT_SICKLEAVE_120)")
        
        citation_id = "CIT_SICKLEAVE_120"
        if citation_id not in self.citations:
            print(f"   ❌ Citation {citation_id} not found")
            return
        
        # Look for sick leave content
        pdf_name = "sample_calpers_document.pdf"
        keywords = ["sick leave", "120 days", "2,000 hours", "conversion", "service credit"]
        pages = [2]  # Sick leave content is on page 2
        
        pids = self.find_paragraphs_by_keywords(pdf_name, keywords, pages)
        
        if pids:
            self.citations[citation_id]["enhanced_source"] = {
                "pdf": pdf_name,
                "paragraph_ids": pids,
                "enhancement_notes": "Specific paragraphs about 120-day rule and sick leave conversion"
            }
            print(f"   ✅ Enhanced with {len(pids)} paragraph IDs")
        else:
            print(f"   ❌ No matching paragraphs found")
    
    def enhance_final_compensation_citation(self):
        """Enhance CIT_FC_PEPRA_36 with specific paragraph IDs."""
        print("\n🔍 Enhancing Final Compensation Citation (CIT_FC_PEPRA_36)")
        
        citation_id = "CIT_FC_PEPRA_36"
        if citation_id not in self.citations:
            print(f"   ❌ Citation {citation_id} not found")
            return
        
        # Look for final compensation content
        pdf_name = "sample_calpers_document.pdf" 
        keywords = ["final compensation", "36-month", "36 month", "highest average", "consecutive", "pepra"]
        pages = [2]  # Final compensation content is on page 2
        
        pids = self.find_paragraphs_by_keywords(pdf_name, keywords, pages)
        
        if pids:
            self.citations[citation_id]["enhanced_source"] = {
                "pdf": pdf_name,
                "paragraph_ids": pids,
                "enhancement_notes": "Specific paragraphs about PEPRA 36-month final compensation calculation"
            }
            print(f"   ✅ Enhanced with {len(pids)} paragraph IDs")
        else:
            print(f"   ❌ No matching paragraphs found")
    
    def save_enhanced_citations(self):
        """Save the enhanced citations back to the JSONL file."""
        with open(self.citations_file, 'w') as f:
            for citation in self.citations.values():
                f.write(json.dumps(citation) + '\n')
        
        enhanced_count = sum(1 for c in self.citations.values() if 'enhanced_source' in c)
        print(f"\n💾 Saved {len(self.citations)} citations ({enhanced_count} enhanced) to {self.citations_file}")
    
    def show_enhancement_summary(self):
        """Show summary of enhanced citations."""
        print("\n📋 Enhancement Summary:")
        print("-" * 70)
        
        for cit_id, citation in sorted(self.citations.items()):
            if 'enhanced_source' in citation:
                enhanced = citation['enhanced_source']
                print(f"✅ {cit_id}: {citation['title']}")
                print(f"   Enhanced with {len(enhanced['paragraph_ids'])} paragraph IDs")
                print(f"   Source: {enhanced['pdf']}")
                print(f"   Note: {enhanced['enhancement_notes']}")
                print()

def main():
    print("🔧 Enhancing Citations with Paragraph IDs")
    print("=" * 50)
    
    enhancer = CitationEnhancer()
    
    # Enhance specific citations incrementally
    enhancer.enhance_benefit_factor_citation()
    enhancer.enhance_cola_citation()
    enhancer.enhance_sick_leave_citation()
    enhancer.enhance_final_compensation_citation()
    
    # Save enhanced citations
    enhancer.save_enhanced_citations()
    
    # Show summary
    enhancer.show_enhancement_summary()
    
    print("✅ Citation enhancement complete!")

if __name__ == "__main__":
    main()