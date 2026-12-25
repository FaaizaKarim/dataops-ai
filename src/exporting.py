import json
from pathlib import Path
import duckdb
import pandas as pd


def export_jsonl(chunks, path):
    with open(path, "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    return len(chunks)


def export_jsonl(chunks, path):
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        for c in chunks:
            f.write(json.dumps(c, ensure_ascii=False) + "\n")
    return len(chunks)


def export_parquet(df: pd.DataFrame, path: str) -> str:
    out_path = Path(path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_parquet(out_path, index=False)
    return str(out_path)


def query_parquet_duckdb(parquet_path: str, sql: str) -> pd.DataFrame:
    con = duckdb.connect()
    try:
        safe_path = str(Path(parquet_path)).replace("'", "''")
        query = sql.replace("{parquet}", f"read_parquet('{safe_path}')")
        return con.execute(query).df()
    finally:
        con.close()