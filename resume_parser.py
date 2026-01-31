import pdfplumber

def extract_text_from_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:  # avoid None errors
                text += page_text + "\n"

    return text


# Run only when this file is executed directly
if __name__ == "__main__":
    resume_path = "sample_resume.pdf"
    extracted_text = extract_text_from_pdf(resume_path)
    print("===== RESUME TEXT =====")
    print(extracted_text)
