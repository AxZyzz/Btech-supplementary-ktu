import os
from pypdf import PdfReader

def extract_text_from_pdfs():
    files = [f for f in os.listdir('.') if f.endswith('.pdf')]
    for file in files:
        print(f"Extracting text from {file}...")
        try:
            reader = PdfReader(file)
            text = ""
            for page in reader.pages:
                text += page.extract_text() + "\n"
            
            txt_filename = file.replace('.pdf', '.txt')
            with open(txt_filename, 'w', encoding='utf-8') as f:
                f.write(text)
            print(f"Saved to {txt_filename}")
        except Exception as e:
            print(f"Error extracting {file}: {e}")

if __name__ == "__main__":
    extract_text_from_pdfs()
