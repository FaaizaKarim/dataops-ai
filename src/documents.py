import json
import csv
from pypdf import PdfReader

def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return text


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data

def json_to_text(items):
    blocks = []
    for item in items:
        blocks.append("Q: " + item["question"] + "\nA: " + item["answer"])
    return "\n\n".join(blocks)


def csv_to_text(path):
    blocks = []
    with open(path, "r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            parts = [key + ": " + value for key, value in row.items()]
            blocks.append("\n".join(parts))
    return "\n\n".join(blocks)

def load_pdf(path):
    reader = PdfReader(path)
    pages = []
    for page in reader.pages:
        pages.append(page.extract_text() or "")
    return "\n\n".join(pages)