import PyPDF2 as pdf

def extract_text_from_pdf(file)->str:
    # Read the PDF file
    """Extract text from a PDF file."""
    
    try:
        reader = pdf.PdfReader(file)
       # Extract text from each page
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        return str(e)