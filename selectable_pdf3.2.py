import fitz  # PyMuPDF

def annotate_pdf(input_pdf_path, output_pdf_path):
    # Open the input PDF
    doc = fitz.open(input_pdf_path)

    for page_num in range(len(doc)):
        page = doc[page_num]
        words = page.get_text("words")  # (x0, y0, x1, y1, word, block_no, line_no, word_no)

        for i, w in enumerate(words):
            x0, y0, x1, y1, word = w[:5]
            rect = fitz.Rect(x0, y0, x1, y1) + [0, -10, 0, -10]  # moves the rectangle upwards by 10 points to avoid overlapping with the original text

            # Add text field
            page.add_textfield(
                name=f"field_{page_num}_{i}",
                value=word,
                rect=rect,
                font="helv",
                fontsize=8,
                color=(0, 0, 0),  # Text color: black
                fill=(1, 1, 0)    # Background: yellow
            )

    # Save the PDF with form fields
    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()

# Example usage
annotate_pdf("test2.pdf", "output.pdf")