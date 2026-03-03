from pypdf import PdfReader

def extract_text_from_pdf(file_path):
    text = ""
    
    reader = PdfReader(file_path)
    
    for page in reader.pages:
        text += page.extract_text() + "\n"
    
    return text


# Test locally (temporary testing block)
if __name__ == "__main__":
    sample_file = "sample_resume.pdf"  # change this name later
    extracted_text = extract_text_from_pdf(sample_file)
    print(extracted_text)