import fitz  # PyMuPDF

def annotate_pdf(input_pdf_path, output_pdf_path):
    # Open the input PDF
    doc = fitz.open(input_pdf_path)

    for page_num in range(len(doc)):
        page = doc[page_num]
        words = page.get_text("words")  # (x0, y0, x1, y1, word, block_no, line_no, word_no)

        if words:
            # Text is selectable, add highlights
            for w in words:
                x0, y0, x1, y1, word = w[:5]
                rect = fitz.Rect(x0, y0, x1, y1)
                page.add_highlight_annot(rect)
        else:
            # No selectable text, add a placeholder selectable text layer
            print(f"Warning: No selectable text on page {page_num}. Adding placeholder text.")
            rect = fitz.Rect(50, 50, 200, 100)  # Arbitrary position
            page.insert_textbox(
                rect,
                "Hi, My name is Sai!!",
                fontsize=12,
                fontname="helv",
                color=(0, 0, 0)
            )
            # Add a highlight to "paint" the placeholder
            page.add_highlight_annot(rect)

    # Save the PDF without flattening
    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()

# Example usage
annotate_pdf("test2.pdf", "output.pdf")