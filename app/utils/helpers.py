import re

def clean_text(text):
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_into_sentences(text):
    return re.split(r'(?<=[.!?]) +', text)