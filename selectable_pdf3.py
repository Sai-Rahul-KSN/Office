pip install fitz
import fitz  # PyMuPDF

def annotate_pdf(input_pdf_path, output_pdf_path):
    doc = fitz.open(input_pdf_path)

    for page_num in range(len(doc)):
        page = doc[page_num]
        words = page.get_text("words")  # (x0, y0, x1, y1, word, block_no, line_no, word_no)

        for w in words:
            x0, y0, x1, y1, word = w[:5]
            rect = fitz.Rect(x0, y0, x1, y1)

            # Add FreeText annotation
            page.add_freetext_annot(
                rect,
                text=word,
                fontsize=8,
                fontname="helv",  # Helvetica
                color=(0, 0, 0),  # Text color: black
                fill_color=(1, 1, 0),  # Background: yellow
                rotate=0
            )

    doc.save(output_pdf_path)
    doc.close()

# Example usage
annotate_pdf("test1.pdf", "output.pdf")
