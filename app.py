import json
import re
from pathlib import Path

import pandas as pd
import streamlit as st

from src.exporting import export_parquet, query_parquet_duckdb

st.set_page_config(page_title="DataOps AI", layout="wide")
st.title("DataOps AI : Quality & RAG Console")

processed_dir = Path("data/processed")
report_path = processed_dir / "report.txt"
clean_csv = processed_dir / "clean.csv"
clean_parquet = processed_dir / "clean.parquet"

tab1, tab2, tab3 = st.tabs(["Data Quality & DuckDB", "RAG Chunks", "Search Demo"])

with tab1:
    if report_path.exists():
        st.subheader("Audit Report")
        st.code(report_path.read_text(encoding="utf-8"), language="text")

    if clean_csv.exists() and not clean_parquet.exists():
        if st.button("Generate clean.parquet"):
            df_tmp = pd.read_csv(clean_csv, low_memory=False)
            export_parquet(df_tmp, str(clean_parquet))
            st.rerun()

    if clean_parquet.exists():
        st.subheader("DuckDB SQL over clean.parquet")
        sql = st.text_area("SQL query (use {parquet})", "SELECT COUNT(*) AS row_count FROM {parquet}")
        if st.button("Run Query"):
            res = query_parquet_duckdb(str(clean_parquet), sql)
            st.dataframe(res, use_container_width=True)

jsonl_files = sorted(processed_dir.glob("*chunks*.jsonl")) if processed_dir.exists() else []
records = []
for jf in jsonl_files:
    for line in jf.read_text(encoding="utf-8").splitlines():
        if line.strip():
            row = json.loads(line)
            row["_file"] = jf.name
            records.append(row)

with tab2:
    st.subheader(f"Loaded Chunks ({len(records)})")
    if records:
        st.dataframe(pd.DataFrame(records)[["_file", "chunk_id", "heading", "word_count", "text"]], use_container_width=True)
    else:
        st.info("No *chunks*.jsonl files found in data/processed/.")

with tab3:
    st.subheader("Keyword / Token Overlap Search")
    query = st.text_input("Search query", "audit score completeness")
    if query and records:
        q_tokens = set(re.findall(r"\w+", query.lower()))
        scored = []
        for r in records:
            hay = f"{r.get('heading', '')} {r.get('text', '')}".lower()
            h_tokens = set(re.findall(r"\w+", hay))
            score = len(q_tokens & h_tokens)
            scored.append((score, r))
        scored.sort(key=lambda x: x[0], reverse=True)
        for score, r in scored[:5]:
            st.markdown(f"**Score: {score}** : `{r['_file']}` | `{r.get('heading', 'untitled')}`")
            st.write(r.get("text", "")[:500])