"""
Enhanced Citation System for Calculator Service

Provides paragraph-level citation lookup and enhanced audit trails.
"""

import json
from pathlib import Path
from typing import Dict, List, Optional

class EnhancedCitationSystem:
    def __init__(self):
        self.data_dir = Path(__file__).resolve().parents[2] / "data"
        self.citations = self._load_citations()
        self.paragraphs = self._load_paragraphs()
    
    def _load_citations(self) -> Dict[str, dict]:
        """Load enhanced citations."""
        citations = {}
        citations_file = self.data_dir / "plans" / "calpers" / "citations.jsonl"
        
        if citations_file.exists():
            with open(citations_file, 'r') as f:
                for line in f:
                    citation = json.loads(line.strip())
                    citations[citation['id']] = citation
        
        return citations
    
    def _load_paragraphs(self) -> Dict[str, dict]:
        """Load paragraph index by PID."""
        paragraphs = {}
        source_pdfs_dir = self.data_dir / "source_pdfs"
        
        for jsonl_file in source_pdfs_dir.glob("*.jsonl"):
            with open(jsonl_file, 'r') as f:
                for line in f:
                    paragraph = json.loads(line.strip())
                    paragraphs[paragraph['pid']] = paragraph
        
        return paragraphs
    
    def get_enhanced_citation_info(self, citation_ids: List[str]) -> dict:
        """Get enhanced citation information including paragraph details."""
        enhanced_info = {
            "basic_citations": [],
            "enhanced_citations": [],
            "paragraph_details": []
        }
        
        for cit_id in citation_ids:
            if cit_id not in self.citations:
                continue
            
            citation = self.citations[cit_id]
            
            # Basic citation info
            basic_info = {
                "id": cit_id,
                "title": citation["title"],
                "source_pdf": citation.get("source_pdf"),
                "pages": citation.get("pages", [])
            }
            enhanced_info["basic_citations"].append(basic_info)
            
            # Enhanced info if available
            if "enhanced_source" in citation:
                enhanced = citation["enhanced_source"]
                enhanced_info["enhanced_citations"].append({
                    "id": cit_id,
                    "enhanced_pdf": enhanced["pdf"],
                    "paragraph_count": len(enhanced["paragraph_ids"]),
                    "enhancement_notes": enhanced["enhancement_notes"]
                })
                
                # Add paragraph details
                for pid in enhanced["paragraph_ids"]:
                    if pid in self.paragraphs:
                        paragraph = self.paragraphs[pid]
                        enhanced_info["paragraph_details"].append({
                            "citation_id": cit_id,
                            "pid": pid,
                            "pdf": paragraph["pdf"],
                            "page": paragraph["page"],
                            "block": paragraph["block"],
                            "text": paragraph["text"]
                        })
        
        return enhanced_info
    
    def format_citation_audit_trail(self, citation_ids: List[str]) -> List[dict]:
        """Format citation info for audit trail in calculator responses."""
        enhanced_info = self.get_enhanced_citation_info(citation_ids)
        audit_trail = []
        
        for basic in enhanced_info["basic_citations"]:
            # Find corresponding enhanced citation
            enhanced = next(
                (e for e in enhanced_info["enhanced_citations"] if e["id"] == basic["id"]), 
                None
            )
            
            # Find paragraph details for this citation
            paragraphs = [
                p for p in enhanced_info["paragraph_details"] 
                if p["citation_id"] == basic["id"]
            ]
            
            audit_entry = {
                "rule_id": basic["id"],
                "title": basic["title"],
                "source": {
                    "original_pdf": basic["source_pdf"],
                    "pages": basic["pages"]
                },
                "citation_ids": [basic["id"]]
            }
            
            # Add enhanced information if available
            if enhanced:
                audit_entry["enhanced_source"] = {
                    "pdf": enhanced["enhanced_pdf"],
                    "paragraph_count": enhanced["paragraph_count"],
                    "enhancement_notes": enhanced["enhancement_notes"]
                }
            
            # Add paragraph-level precision if available
            if paragraphs:
                audit_entry["paragraph_precision"] = [
                    {
                        "pid": p["pid"],
                        "location": f"Page {p['page']}, Block {p['block']}",
                        "text_preview": p["text"][:100] + ("..." if len(p["text"]) > 100 else "")
                    }
                    for p in paragraphs
                ]
            
            audit_trail.append(audit_entry)
        
        return audit_trail

# Global instance for the calculator service
enhanced_citations = EnhancedCitationSystem()