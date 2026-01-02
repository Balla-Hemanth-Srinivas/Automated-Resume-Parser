import pdfplumber
from docx import Document
import os

def extract_text_from_pdf(file_path):
    """
    Extract text from PDF file using pdfplumber
    
    Args:
        file_path (str): Path to PDF file
        
    Returns:
        str: Extracted text content
    """
    text = ""
    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    return text.strip()

def extract_text_from_docx(file_path):
    """
    Extract text from DOCX file using python-docx
    
    Args:
        file_path (str): Path to DOCX file
        
    Returns:
        str: Extracted text content
    """
    text = ""
    try:
        doc = Document(file_path)
        for paragraph in doc.paragraphs:
            text += paragraph.text + "\n"
    except Exception as e:
        raise Exception(f"Error extracting text from DOCX: {str(e)}")
    
    return text.strip()

def extract_text(file_path):
    """
    Extract text from file based on extension
    
    Args:
        file_path (str): Path to file (PDF or DOCX)
        
    Returns:
        str: Extracted text content
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")
    
    file_extension = os.path.splitext(file_path)[1].lower()
    
    if file_extension == '.pdf':
        return extract_text_from_pdf(file_path)
    elif file_extension in ['.docx', '.doc']:
        return extract_text_from_docx(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_extension}")
