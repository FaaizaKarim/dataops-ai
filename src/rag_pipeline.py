import os

from src.documents import load_text, load_json, json_to_text, csv_to_text, load_pdf
from src.chunking import chunk_text
from src.exporting import export_jsonl


def run_rag_pipeline(input_path, output_path):
    if input_path.endswith(".json"):
        text = json_to_text(load_json(input_path))
    elif input_path.endswith(".csv"):
        text = csv_to_text(input_path)
    elif input_path.endswith(".pdf"):
        text = load_pdf(input_path)
    else:
        text = load_text(input_path)
    source = os.path.basename(input_path)
    chunks = chunk_text(text, source)
    return export_jsonl(chunks, output_path)