import argparse
import uuid

def chunk_text(text, chunk_size=800):
    """
    Chunks a text into smaller segments.

    Args:
        text: The text to chunk.
        chunk_size: The size of a chunk in tokens.

    Returns:
        A list of text chunks.
    """
    chunks = []
    tokens = text.split()
    for i in range(0, len(tokens), chunk_size):
        chunks.append(' '.join(tokens[i:i + chunk_size]))
    return chunks

def chunk_pages(pages, chunk_size=800):
    """
    Chunks the content of a list of pages.

    Args:
        pages: A list of dictionaries, where each dictionary contains the URL, title, and content of a page.
        chunk_size: The size of a chunk in tokens.

    Returns:
        A list of dictionaries, where each dictionary contains the URL, title, chunk ID, and chunk content.
    """
    chunked_pages = []
    for page in pages:
        url = page['url']
        title = page.get('title', 'No Title') # Use .get for safety
        content = page['content']
        chunks = chunk_text(content, chunk_size)
        for i, chunk in enumerate(chunks):
            chunk_uuid = uuid.uuid5(uuid.NAMESPACE_URL, f"{url}#{i}")
            chunked_pages.append({
                'url': url,
                'title': title,
                'chunk_id': str(chunk_uuid),
                'text_chunk': chunk
            })
    return chunked_pages

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Chunk text content.')
    # This script is intended to be used as a module, but we can add a simple CLI for testing.
    # For example, reading from a file and writing to another.
    print("This script is intended to be used as a module.")