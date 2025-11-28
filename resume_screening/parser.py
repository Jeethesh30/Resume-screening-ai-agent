import pdfplumber
import docx
import os

class ResumeParser:
    def parse_pdf(self, file_path):
        with pdfplumber.open(file_path) as pdf:
            text = "\n".join(page.extract_text() or "" for page in pdf.pages)
        return text

    def parse_docx(self, file_path):
        doc = docx.Document(file_path)
        return "\n".join([para.text for para in doc.paragraphs])

    def parse_txt(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()

    def parse_resume(self, file_path):
        ext = os.path.splitext(file_path)[1].lower()
        if ext == '.pdf':
            return self.parse_pdf(file_path)
        elif ext == '.docx':
            return self.parse_docx(file_path)
        elif ext == '.txt':
            return self.parse_txt(file_path)
        else:
            raise ValueError('Unsupported file type: ' + ext)

class JobDescriptionParser:
    def parse(self, file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
