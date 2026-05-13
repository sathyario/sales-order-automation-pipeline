# 📦 Sales Order Automation (SOA) — Revalgo

> Multi-tenant AI pipeline automating **100–150 B2B customer order emails per day** across PDF, image, and HTML inputs. Each tenant has its own extraction rules, ERP routing, and retrieval pipeline — all orchestrated via Azure Logic Apps and LangChain.

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    subgraph INTAKE["📧 Email Intake — Azure Logic Apps"]
        A1[Customer Order Email]
        A2{Format Detection}
        A3[PDF Attachment]
        A4[Image Attachment]
        A5[HTML Email Body]
    end

    subgraph TENANT["🏢 Multi-Tenant Router"]
        B1[Tenant Identifier]
        B2[Tenant Config Loader\nPrompt Pack + ERP Rules]
        B3[Retry + Error Handler]
    end

    subgraph EXTRACTION["🔍 Format-Specific Extraction Pipelines"]
        C1[PDF Text Extractor\npdfplumber / PyMuPDF]
        C2[Image OCR Pipeline\nTesseract / EasyOCR]
        C3[HTML Parser\nBeautifulSoup]
        C4[LLM Structured Extraction\nOpenAI Function Calling\nLine Items + Quantities\nPart Numbers + Pricing]
    end

    subgraph RETRIEVAL["📚 Multi-Flow Retrieval + RAG Ranking"]
        D1[Product Code Lookup\nVector Search]
        D2[BM25 Keyword Match\nPart Number / SKU]
        D3[Elasticsearch Full-Text\nProduct Catalog]
        D4[DB Direct Lookup\nExact SKU Match]
        D5[RAG-Based Ranking\nConfidence Score Assembly]
        D6[Salesperson Review Queue\nAmbiguous Items Flagged]
    end

    subgraph ERP["🏭 ERP Dispatch"]
        E1{ERP Router}
        E2[Infor ERP\nREST API]
        E3[Eclipse ERP\nREST API]
        E4[Mincron ERP\nREST API]
    end

    subgraph OUTPUT["✅ Output"]
        F1[Order Confirmation\nStructured JSON]
        F2[Salesperson Dashboard\nReview + Approve]
        F3[ERP Order Created]
        F4[Audit Log\nElasticsearch]
    end

    A1 --> A2
    A2 -->|PDF| A3
    A2 -->|Image| A4
    A2 -->|HTML| A5

    A3 & A4 & A5 --> B1
    B1 --> B2
    B2 --> B3

    A3 --> C1
    A4 --> C2
    A5 --> C3
    C1 & C2 & C3 --> C4

    C4 --> D1
    C4 --> D2
    C4 --> D3
    C4 --> D4
    D1 & D2 & D3 & D4 --> D5
    D5 -->|Low Confidence| D6
    D5 -->|High Confidence| E1
    D6 --> F2

    E1 -->|Client A| E2
    E1 -->|Client B| E3
    E1 -->|Client C| E4

    E2 & E3 & E4 --> F1
    F1 --> F3
    F3 --> F4
    F2 -->|Approved| E1

    style INTAKE fill:#1e3a5f,color:#fff
    style TENANT fill:#2d4a22,color:#fff
    style EXTRACTION fill:#4a2222,color:#fff
    style RETRIEVAL fill:#2a2a4a,color:#fff
    style ERP fill:#4a3a00,color:#fff
    style OUTPUT fill:#1a3a3a,color:#fff
```

---

## 🔀 Three Extraction Pipelines

### Pipeline 1 — 📄 PDF Orders
```
Email with PDF → Azure Logic App trigger
              → pdfplumber / PyMuPDF text extraction
              → LLM structured extraction (OpenAI function calling)
              → Output: [line_items, part_numbers, quantities, pricing]
```

### Pipeline 2 — 🖼️ Image Orders (Scanned / Photo)
```
Email with image → Azure Logic App trigger
                → Tesseract / EasyOCR text recognition
                → Pre-processing (deskew, denoise, binarize)
                → LLM structured extraction
                → Output: [line_items, part_numbers, quantities]
```

### Pipeline 3 — 🌐 HTML Email Orders
```
HTML email body → Azure Logic App trigger
               → BeautifulSoup HTML parsing
               → Table + structured element extraction
               → LLM structured extraction
               → Output: [line_items, part_numbers, quantities, pricing]
```

---

## 📚 Multi-Flow Retrieval Pipeline

Each extracted line item is matched against the product catalog using **4 parallel retrieval methods**:

| Flow | Method | Best For |
|---|---|---|
| Flow 1 | **Vector Search** | Semantic product description matching |
| Flow 2 | **BM25** | Exact part number / SKU keyword match |
| Flow 3 | **Elasticsearch** | Full-text product catalog search |
| Flow 4 | **DB Direct Lookup** | Exact SKU — highest confidence |

Results are assembled with **RAG-based confidence scoring**:
- High confidence → auto-routed to ERP
- Low confidence → flagged in salesperson review queue with ranked alternatives

---

## 🏢 Multi-Tenant Architecture

Each B2B client runs through its own completely isolated pipeline:

```
Tenant: Client A (Electrical Distributor)
├── Azure Logic App: client_a_workflow
├── Prompt Pack: electrical_parts_extraction_v3
├── ERP: Infor (REST API)
├── Product Catalog: 50,000 SKUs
└── Retry Policy: 3 attempts, exponential backoff

Tenant: Client B (Industrial Supplier)
├── Azure Logic App: client_b_workflow
├── Prompt Pack: industrial_parts_extraction_v2
├── ERP: Eclipse (REST API)
├── Product Catalog: 120,000 SKUs
└── Retry Policy: 3 attempts, exponential backoff

Tenant: Client C (HVAC Parts)
├── Azure Logic App: client_c_workflow
├── Prompt Pack: hvac_parts_extraction_v1
├── ERP: Mincron (REST API)
└── Product Catalog: 30,000 SKUs
```

---

## 🏭 ERP Integrations

| ERP | Integration Method | Data Sent |
|---|---|---|
| **Infor** | REST API | Structured order JSON, line items |
| **Eclipse** | REST API | Structured order JSON, customer code |
| **Mincron** | REST API | Structured order JSON, pricing |

---

## ⚡ Performance Highlights

| Metric | Result |
|---|---|
| Daily Order Volume | 100–150 B2B emails/day automated |
| Input Formats Supported | PDF, Image (JPG/PNG), HTML |
| Retrieval Methods | 4 parallel (Vector + BM25 + Elasticsearch + DB) |
| ERP Integrations | 3 (Infor, Eclipse, Mincron) |
| Manual Effort Reduction | Significant — only ambiguous items need review |

---

## 🧑‍💻 Tech Stack

| Layer | Technology |
|---|---|
| Workflow Orchestration | Azure Logic Apps |
| Serverless Functions | Azure Functions |
| LLM Extraction | OpenAI (function calling for structured output) |
| LLM Framework | LangChain |
| OCR | Tesseract, EasyOCR |
| Search | Elasticsearch, Vector Search |
| Backend | Python, REST APIs |
| Storage | Azure Blob (attachments), SQL (order records) |

---

## 📁 Repository Structure

```
sales-order-automation/
├── extraction/
│   ├── pdf_extractor.py          # PDF text extraction
│   ├── image_ocr.py              # Tesseract + EasyOCR pipeline
│   ├── html_parser.py            # BeautifulSoup HTML extraction
│   └── llm_extractor.py          # OpenAI function calling extraction
├── retrieval/
│   ├── vector_search.py          # Semantic product matching
│   ├── bm25_search.py            # Keyword SKU matching
│   ├── elasticsearch_search.py   # Full-text catalog search
│   ├── db_lookup.py              # Direct SKU database lookup
│   └── rag_ranker.py             # Confidence score assembly
├── tenants/
│   ├── tenant_router.py          # Tenant identification + config load
│   ├── configs/
│   │   ├── client_a.yaml
│   │   ├── client_b.yaml
│   │   └── client_c.yaml
│   └── prompt_packs/             # Per-tenant LLM prompts
├── erp/
│   ├── infor_client.py
│   ├── eclipse_client.py
│   └── mincron_client.py
├── azure/
│   ├── logic_app_definitions/    # Azure Logic App JSON configs
│   └── function_app/             # Azure Functions code
├── review/
│   └── salesperson_queue.py      # Low-confidence item flagging
└── README.md
```

---

## ✅ Key Achievements

- 📧 **100–150 orders/day** automated — zero manual data entry for high-confidence orders
- 🖼️ **3 input formats** handled (PDF, image OCR, HTML) with format-specific pipelines
- 🔍 **4-flow retrieval** (vector + BM25 + Elasticsearch + DB) with RAG confidence ranking
- 🏢 **Multi-tenant** — isolated Logic App workflows + prompt packs per client
- 🔌 **3 ERP systems** integrated via REST APIs (Infor, Eclipse, Mincron)

---

## 🚀 Setup

```bash
git clone https://github.com/yourusername/sales-order-automation
cd sales-order-automation
pip install -r requirements.txt
cp .env.example .env   # Add Azure, OpenAI, Elasticsearch, ERP API keys
```
