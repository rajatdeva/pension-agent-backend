#!/usr/bin/env python3
"""
Create a sample CalPERS PDF for testing the ingestion script.
This simulates what an official CalPERS document might look like.
"""

import fitz  # PyMuPDF
from pathlib import Path

def create_sample_calpers_pdf():
    """Create a sample CalPERS PDF document for testing."""
    
    # Create new PDF document
    doc = fitz.open()
    
    # Add first page
    page1 = doc.new_page()
    
    # Page 1 content - Benefit Factor Chart
    page1_text = """
CalPERS 2% at 62 Benefit Factor Chart

This chart shows the age factors for members retiring under the 2% at 62 formula.

Age at Retirement    Benefit Factor
52.00                1.250%
52.25                1.275%
52.50                1.300%
...
62.00                2.000%
62.25                2.025%
62.50                2.050%
...
67.00                2.500%

Note: For ages 67 and above, the benefit factor is capped at 2.500%.

The benefit calculation formula is:
Monthly Allowance = Age Factor × Final Average Salary × Service Credit

This chart is effective for PEPRA members (hired on or after January 1, 2013).
"""
    
    # Insert text into page 1
    page1.insert_text((72, 72), page1_text, fontsize=12)
    
    # Add second page
    page2 = doc.new_page()
    
    # Page 2 content - Final Compensation Rules
    page2_text = """
Final Compensation Calculation

For PEPRA members, final compensation is calculated as the highest average 
annual compensation earnable during a consecutive 36-month period.

Key Rules:
1. Must be based on a 36-month consecutive period
2. Only "compensation earnable" counts (excludes overtime, bonuses, etc.)
3. Reciprocity may allow use of compensation from another system

Sick Leave Conversion:
Members who retire within 120 days of separation may convert unused sick 
leave to service credit. The conversion rate is 2,000 hours = 1 year of 
service credit.

Important: Converted sick leave counts for benefit calculation but not 
for eligibility or vesting purposes.
"""
    
    # Insert text into page 2
    page2.insert_text((72, 72), page2_text, fontsize=12)
    
    # Add third page
    page3 = doc.new_page()
    
    # Page 3 content - COLA Information
    page3_text = """
Cost of Living Adjustment (COLA)

CalPERS provides annual cost of living adjustments to protect retirees 
against inflation.

COLA Rules for State Members:
- Maximum annual increase: 2.0%
- Based on the Consumer Price Index (CPI)
- Paid in May of each year
- Purchasing Power Protection Act (PPPA) floor: 75% of original benefit

If CPI exceeds 2%, the excess is "banked" for future years when CPI is 
below 2%.

The PPPA ensures that even with multiple years of low or negative CPI, 
your benefit will not fall below 75% of your original retirement allowance.

This protection helps ensure retirees maintain their standard of living 
throughout retirement.
"""
    
    # Insert text into page 3
    page3.insert_text((72, 72), page3_text, fontsize=12)
    
    # Save the document
    output_path = Path("data/source_pdfs/sample_calpers_document.pdf")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(output_path))
    doc.close()
    
    print(f"✅ Created sample CalPERS PDF: {output_path}")
    print(f"   Pages: 3")
    print(f"   Content: Benefit factors, final compensation, and COLA rules")
    
    return output_path

if __name__ == "__main__":
    create_sample_calpers_pdf()