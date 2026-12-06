import pymupdf
import requests


def is_path_url(path: str) -> bool:
    return path.startswith(("http://", "https://"))


def extract_text(pdf_path: str) -> dict:
    if is_path_url(pdf_path):
        response = requests.get(pdf_path, timeout=30)
        response.raise_for_status()

        doc = pymupdf.open(
            stream=response.content,
            filetype="pdf"
        )
    else:
        doc = pymupdf.open(pdf_path)

    try:
        pages = []

        for page_number, page in enumerate(doc, start=1):
            pages.append({
                "page_number": page_number,
                "content": page.get_text("text", sort=True)
            })

        return {
            "paper_pages": pages,
            "paper_text": "\n\n".join(
                page["content"] for page in pages
            ),
            "page_count": len(pages)
        }

    finally:
        doc.close()