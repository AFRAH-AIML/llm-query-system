import fitz  # PyMuPDF
import requests
import tempfile

def process_document(url):
    response = requests.get(url)
    if "pdf" in url:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
            tmp.write(response.content)
            doc = fitz.open(tmp.name)
            text = "\n".join([page.get_text() for page in doc])
            return text
    else:
        raise ValueError("Unsupported document format")