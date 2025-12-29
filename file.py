from pypdf import PdfReader
from docx import Document

class FileExtractor:
    def __init__(self, file_path):
        self.file_path = file_path

    def extract_text(self):
        file_path = self.file_path
        if file_path.lower().endswith('.pdf'):
            reader = PdfReader(file_path)
            text = ''
            for page in reader.pages:
                text += page.extract_text() + '\n'
                return text
        elif file_path.lower().endswith('.txt'):
            with open(file_path, 'r', encoding='utf-8') as file:
                return file.read()
        elif file_path.lower().endswith('.docx'):    
            doc = Document(file_path)
            text = ''
            for para in doc.paragraphs:
                text += para.text + '\n'
            return text
        
    
        
    
            



