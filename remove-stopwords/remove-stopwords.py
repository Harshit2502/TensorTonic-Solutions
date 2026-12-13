def remove_stopwords(tokens: list, stopwords: list) -> list:
    """
    Returns a list of tokens.
    """
    # Write code here
    kept=[]
    for token in tokens:
        if token not in stopwords:
            kept.append(token)
    return kept
    
    