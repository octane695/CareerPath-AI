
import fitz


def extract_resume_text(uploaded_file):
    try:
        pdf_document = fitz.open(
            stream=uploaded_file.getvalue(),
            filetype="pdf"
        )

        extracted_text = ""

        for page in pdf_document:
            extracted_text += page.get_text() + "\n"

        pdf_document.close()

        if not extracted_text.strip():
            return "No readable text found in this PDF."

        return extracted_text

    except Exception as error:
        return f"Could not read PDF: {error}"
