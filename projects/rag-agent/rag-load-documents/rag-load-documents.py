def chunk_document(text, chunk_size, overlap):
    """
    Returns: normalized overlapping text chunks
    """
    words =  text.split()
    if not words:
        return []
    chunks = []
    step = chunk_size-overlap

    for start in range(0,len(words),step):
        window = words[start:start + chunk_size]
        chunks.append(" ".join(window))
        if start + chunk_size >= len(words):
            break 
    return chunks