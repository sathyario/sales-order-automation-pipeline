"""
Multi-tenant router.
Identifies tenant from email metadata (sender domain, subject prefix, etc.)
Loads tenant-specific: prompt pack, ERP config, product catalog, retry policy.
"""
