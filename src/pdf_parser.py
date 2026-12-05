
import fitz
import os
import re


def validate_pdf(file_path, max_size_mb=10):

    if not os.path.exists(file_path):
        return False, "File does not exist."

    if not file_path.lower().endswith(".pdf"):
        return False, "Invalid file extension."

    size = os.path.getsize(file_path)

    if size == 0:
        return False, "Empty PDF file."

    if size > max_size_mb * 1024 * 1024:
        return False, "PDF exceeds size limit."

    with open(file_path, "rb") as file:
        signature = file.read(5)

    if signature != b"%PDF-":
        return False, "Invalid PDF signature."

    try:
        doc = fitz.open(file_path)

        if doc.needs_pass:
            doc.close()
            return False, "Password-protected PDF."

        if len(doc) == 0:
            doc.close()
            return False, "PDF has no pages."

        doc.close()

    except Exception as error:
        return False, str(error)

    return True, "Valid PDF."


def extract_resume_text(file_path):

    status, message = validate_pdf(file_path)

    if not status:
        raise ValueError(message)

    doc = fitz.open(file_path)

    pages = []

    for page in doc:
        text = page.get_text("text")
        pages.append(text)

    doc.close()

    full_text = "\n".join(pages)

    full_text = re.sub(r'[ \t]+', ' ', full_text)
    full_text = re.sub(r'\n{3,}', '\n\n', full_text)

    if not full_text.strip():
        raise ValueError(
            "No selectable text found. OCR may be required."
        )

    return full_text.strip()


def save_resume_text(text, output_path):

    os.makedirs(
        os.path.dirname(output_path),
        exist_ok=True
    )

    with open(
        output_path,
        "w",
        encoding="utf-8"
    ) as file:

        file.write(text)

    return output_path


if __name__ == "__main__":

    print("Resume PDF Parser Module")
    print("Import extract_resume_text() to use this module.")
