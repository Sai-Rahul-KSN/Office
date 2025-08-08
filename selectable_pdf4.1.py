import fitz  # PyMuPDF

def annotate_pdf(input_pdf_path, output_pdf_path):
    # Open the input PDF
    doc = fitz.open(input_pdf_path)

    for page_num in range(len(doc)):
        page = doc[page_num]

        # Define approximate rectangles for the "CORNER DESCRIPTION" text
        # Adjust these coordinates based on your PDF's layout (in points, 72 per inch)
        # Example coordinates (modify as needed):
        corner_desc_rect = fitz.Rect(50, 50, 200, 80)  # For "E 1/4 corner of Section(s) ___"
        township_rect = fitz.Rect(50, 90, 150, 120)    # For "Township 53 South, Range 31 East"

        # Add selectable text at the original positions
        page.insert_textbox(
            corner_desc_rect,
            "E 1/4 corner of Section(s) ___",
            fontsize=12,
            fontname="helv",
            color=(0, 0, 0)
        )
        page.insert_textbox(
            township_rect,
            "Township 53 South, Range 31 East",
            fontsize=12,
            fontname="helv",
            color=(0, 0, 0)
        )

        # Add highlight annotations to "paint" the text
        page.add_highlight_annot(corner_desc_rect)
        page.add_highlight_annot(township_rect)

    # Save the PDF without flattening
    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()

# Example usage
annotate_pdf("test1.pdf", "output.pdf")