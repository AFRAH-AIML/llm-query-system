def match_clauses(question, chunks):
    return [chunk for chunk in chunks if any(word in chunk.lower() for word in question.lower().split())]