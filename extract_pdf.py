import sys
try:
    import fitz # PyMuPDF
except ImportError:
    print("PyMuPDF not found. Please install it.")
    sys.exit(1)

def extract(pdf_path):
    try:
        doc = fitz.open(pdf_path)
        text = ""
        for page in doc:
            text += page.get_text("text") + "\n---PAGE BREAK---\n"
        with open("pdf_text.txt", "w", encoding="utf-8") as f:
            f.write(text)
        print("Done. Text written to pdf_text.txt")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        extract(sys.argv[1])
    else:
        print("Usage: python extract_pdf.py <pdf_file>")
