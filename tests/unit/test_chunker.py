import pytest
from ingest.chunker import chunk_text

def test_chunk_text_simple():
    """
    Tests that the chunker can chunk a simple text.
    """
    text = "This is a test text that will be chunked."
    chunks = chunk_text(text, chunk_size=5)
    assert len(chunks) == 2
    assert chunks[0] == "This is a test text"
    assert chunks[1] == "that will be chunked."

def test_chunk_text_long():
    """
    Tests that the chunker can handle a long text.
    """
    text = " ".join(["word"] * 20)
    chunks = chunk_text(text, chunk_size=10)
    assert len(chunks) == 2
    assert chunks[0] == "word word word word word word word word word word"
    assert chunks[1] == "word word word word word word word word word word"

def test_chunk_text_no_chunks():
    """
    Tests that the chunker returns one chunk if the text is shorter than the chunk size.
    """
    text = "This is a short text."
    chunks = chunk_text(text, chunk_size=10)
    assert len(chunks) == 1
    assert chunks[0] == text

def test_chunk_text_exact_size():
    """
    Tests that the chunker can handle text that is exactly the chunk size.
    """
    text = " ".join(["word"] * 10)
    chunks = chunk_text(text, chunk_size=10)
    assert len(chunks) == 1
    assert chunks[0] == text