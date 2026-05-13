"""
Image OCR Pipeline.
Pre-processing: deskew, denoise, binarize for accuracy.
OCR engines: Tesseract (primary) + EasyOCR (fallback).
Handles: JPG, PNG, TIFF order photos/scans.
"""
