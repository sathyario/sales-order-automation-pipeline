"""
LLM Structured Extraction using OpenAI Function Calling.
Input: raw text from PDF/OCR/HTML extractors.
Output: structured JSON with line_items, part_numbers, quantities, pricing.

Uses function calling to guarantee structured output schema.
Handles ambiguous product descriptions, partial SKUs, abbreviations.
"""
from openai import AzureOpenAI

EXTRACTION_SCHEMA = {
    "name": "extract_order",
    "description": "Extract structured order data from B2B order text",
    "parameters": {
        "type": "object",
        "properties": {
            "line_items": {
                "type": "array",
                "items": {
                    "type": "object",
                    "properties": {
                        "part_number": {"type": "string"},
                        "description": {"type": "string"},
                        "quantity": {"type": "number"},
                        "unit_price": {"type": "number"}
                    }
                }
            },
            "customer_po": {"type": "string"},
            "delivery_address": {"type": "string"}
        }
    }
}
