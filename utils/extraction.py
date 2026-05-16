import PyPDF2
import docx2txt
import io

def extract_text_from_pdf(file) -> str:
    """Extracts text from a PDF file."""
    try:
        pdf_reader = PyPDF2.PdfReader(file)
        text = ""
        for page in pdf_reader.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"
        return text
    except Exception as e:
        return f"Error extracting from PDF: {str(e)}"

def extract_text_from_docx(file) -> str:
    """Extracts text from a DOCX file."""
    try:
        text = docx2txt.process(file)
        return text
    except Exception as e:
        return f"Error extracting from DOCX: {str(e)}"

def extract_text(file) -> str:
    """Determines file type and extracts text accordingly."""
    if file.name.endswith(".pdf"):
        return extract_text_from_pdf(file)
    elif file.name.endswith(".docx"):
        return extract_text_from_docx(file)
    else:
        return "Unsupported file format."
