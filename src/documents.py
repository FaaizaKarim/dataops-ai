import json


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