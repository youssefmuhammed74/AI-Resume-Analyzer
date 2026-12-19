from pypdf import PdfReader
from pathlib import Path



def extract_text_from_pdf(file_path:str)-> str:
    """
    Extract  text content from a PDF resume.
    """

    pdf_path = Path(file_path)

    if not pdf_path.exists():
        raise FileNotFoundError("Resume PDF file was not found")

    if pdf_path.suffix.lower() != '.pdf':
        raise ValueError("Only PDF Files are supported")

    reader = PdfReader(str(pdf_path))

    extracted_text = []

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text :
            extracted_text.append(page_text)
    full_text="\n".join(extracted_text).strip()

    if not full_text:
        raise ValueError(
            'No readable text found. The PDF might be scanned or image-based.'
        )
    return full_text