import json


def load_text(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return text


def load_json(path):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data
