from src.chunking import chunk_text


def test_heading_stays_with_paragraph():
    text = "Intro paragraph.\n\n## Topic\n\nTopic paragraph."
    chunks = chunk_text(text, "sample.md")
    topic_chunks = [c for c in chunks if "Topic paragraph." in c["text"]]
    assert len(topic_chunks) == 1
    assert "## Topic" in topic_chunks[0]["text"]
    assert topic_chunks[0]["heading"] == "Topic"