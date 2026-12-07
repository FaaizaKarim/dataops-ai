def chunk_text(text, source, max_chars=500):
    paragraphs = [p.strip() for p in text.split("\n\n") if p.strip()]

    merged = []
    i = 0
    while i < len(paragraphs):
        p = paragraphs[i]
        if p.startswith("#") and i + 1 < len(paragraphs):
            merged.append(p + "\n\n" + paragraphs[i + 1])
            i += 2
        else:
            merged.append(p)
            i += 1
    paragraphs = merged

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
        
    result = []
    for i, c in enumerate(chunks):
        heading = ""
        for line in c.split("\n"):
            if line.startswith("#"):
                heading = line.lstrip("#").strip()
                break
        result.append({
            "chunk_id": i,
            "source": source,
            "heading": heading,
            "char_count": len(c),
            "word_count": len(c.split()),
            "text": c,
        })
    return result