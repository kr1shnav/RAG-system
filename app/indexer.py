import fitz

from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter()


def load_pdf(pdf_path: str):

    document = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document):

        pages.append({
            "page": page_number + 1,
            "text": page.get_text()
        })

    document.close()

    return pages

def chunk_page(pages):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 700,
        chunk_overlap = 500
    )

    chunks = []

    for page in pages:
        texts = splitter.split_text(page["text"])

        for i, chunk in enumerate(texts):

            chunks.append(
                {
                    "page": page["page"],
                    "chunk_id": i,
                    "text": chunk,
                }
            )

    return chunks

