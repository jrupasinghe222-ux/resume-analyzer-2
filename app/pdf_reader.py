"""
PDF Reader Module

Used for extracting text from PDF files.

"""
import fitz


def pdf_to_text (pdf_path: str) -> str:
 
 """
 Extract text from a PDF file.

 Args:
    pdf_path: Path to the PDF file

Returns:
    Extracted text from all pages.

Raises:
    FileNotFoundError: If the PDF file does not exist.

    RuntimeError: If the PDF cannot be opened or read. 

 """
 try:
  # Automatically closes the document when the block exits
  with fitz.open(pdf_path) as document:
   pages = []

   # Extract text from each page
   for page in document:
    page_text = page.get_text()

    # Skip pages that doesn't have text
    if page_text.strip():
     pages.append(page_text)

   return "\n\n".join(pages)
   
 except FileNotFoundError:
  raise FileNotFoundError(f"PDF file not found: {pdf_path}")

 except Exception as error:
  raise RuntimeError(f"Failed to read PDF '{pdf_path}': {error}") from error