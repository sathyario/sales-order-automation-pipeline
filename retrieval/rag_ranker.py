"""
RAG-based Confidence Score Assembly.
Merges results from all 4 retrieval flows.
High confidence (>0.85) → auto-route to ERP.
Low confidence → flag in salesperson review queue with ranked alternatives.
"""
