"""
PDF Extraction Pipeline.
Uses pdfplumber/PyMuPDF to extract text from PDF order attachments.
Handles: multi-page orders, scanned PDFs, tables, line items.
Output passed to llm_extractor for structured parsing.
"""
