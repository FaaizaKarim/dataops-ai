def chunk_text(text, source, max_chars=500):
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]
    chunks = []
    current = ""
    for p in paragraphs:
        if current and len(current) + len(p) + 2 > max_chars:
            chunks.append(current)
            current = p
        elif current:
            current = current + "\n\n" + p
        else:
            current = p
    if current:
        chunks.append(current)
    return [
        {"chunk_id": i, "source": source, "text": c}
        for i, c in enumerate(chunks)
    ]