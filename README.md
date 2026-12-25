# DataOps AI

A modular Python data quality, columnar analytics, and RAG-readiness pipeline with automated testing, CI/CD, and an interactive Streamlit console[cite: 1, 2, 4, 7].

## Key Features

- **Data Ingestion & Cleaning (`src/`):** Multi-format raw ingestion and deterministic cleaning pipelines (whitespace normalization, HTML entity decoding, date casting, schema enforcement, empty-column dropping, missing-value imputation, deduplication, and IQR outlier flagging)[cite: 1, 7].
- **Quality Auditing & Reporting:** Generates human-readable audit reports (`data/processed/report.txt`) tracking completeness, uniqueness, validity, and overall quality scores before and after cleaning[cite: 7, 8].
- **Parquet & DuckDB Analytics (`src/exporting.py`):** Exports cleaned datasets to Parquet via `PyArrow` and runs SQL analytics directly over `clean.parquet` using `DuckDB`[cite: 4, 5].
- **RAG Chunking & JSONL Export (`src/rag_pipeline.py`, `src/chunking.py`):** Splits documents (PDF, JSON, CSV, TXT/MD, DOCX) into metadata-rich chunks (`*chunks*.jsonl`, including `data/processed/pdf_chunks.jsonl`)[cite: 1, 4, 9].
- **Interactive Dashboard (`app.py`):** Streamlit console featuring:
  - Audit report inspection & `clean.parquet` generation
  - DuckDB SQL query runner (`{parquet}`)
  - RAG chunk viewer
  - Token-overlap / keyword search demo[cite: 7, 8, 9]
- **Automated Testing & CI (`.github/workflows/ci.yml`, `tests/`):** GitHub Actions workflow running `pytest` on pushes and pull requests to `main`[cite: 1, 2].

## Project Structure

```text
dataops-ai/
├── .github/workflows/ci.yml   # GitHub Actions pytest CI workflow
├── app.py                     # Streamlit Quality & RAG Console
├── main.py                    # CLI entry point
├── requirements.txt           # Python dependencies
├── data/
│   ├── raw/                   # Input datasets & documents (CSV, JSON, MD, DOCX, PDF)
│   └── processed/             # clean.csv, clean.parquet, report.txt, *.jsonl chunks
├── src/
│   ├── chunking.py
│   ├── cleaning.py
│   ├── cleaning_log.py
│   ├── documents.py
│   ├── exporting.py           # JSONL, Parquet, and DuckDB helpers
│   ├── ingestion.py
│   ├── pipeline.py
│   ├── quality.py
│   ├── rag_pipeline.py
│   ├── regex_rules.py
│   ├── report.py
│   └── schema.py
└── tests/
    ├── test_chunking.py
    └── test_cleaning.py
