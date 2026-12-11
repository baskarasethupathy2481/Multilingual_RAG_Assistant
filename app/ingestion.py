from pathlib import Path

from pypdf import PdfReader
from langchain_core.documents import Document


def load_pdf(file_path: str) -> list[Document]:
    """
    Load a PDF and return its pages as LangChain Document objects.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if not path.is_file():
        raise ValueError(f"Not a file: {file_path}")

    if path.suffix.lower() != ".pdf":
        raise ValueError("Only PDF files are supported.")

    reader = PdfReader(str(path))
    total_pages = len(reader.pages)

    documents = []

    for page_number, page in enumerate(reader.pages):
        page_text = page.extract_text() or ""

        if not page_text.strip():
            continue

        document = Document(
            page_content=page_text,
            metadata={
                "source": str(path),
                "page": page_number,
                "total_pages": total_pages,
            },
        )

        documents.append(document)

    if not documents:
        raise ValueError(
            f"No extractable text found in PDF: {file_path}"
        )

    return documents
