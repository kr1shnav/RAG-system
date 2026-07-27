import fitz


def load_pdf(pdf_path: str):
    """Load a PDF and return text page by page."""

    document = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document):
        text = page.get_text()

        pages.append({
            "page": page_number + 1,
            "text": text
        })

    document.close()

    return pages