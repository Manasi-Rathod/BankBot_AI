from docx import Document


def load_docx(path):
    """Load meaningful paragraphs from a DOCX file."""
    doc = Document(path)
    paragraphs = []

    for para in doc.paragraphs:
        text = para.text.strip()
        if len(text) > 20:
            paragraphs.append(text)

    return paragraphs
