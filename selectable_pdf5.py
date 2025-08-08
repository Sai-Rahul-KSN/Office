import fitz  # PyMuPDF

def annotate_pdf(input_pdf_path, output_pdf_path):
    # Open the input PDF
    doc = fitz.open(input_pdf_path)

    for page_num in range(len(doc)):
        page = doc[page_num]
        
        # Convert page to image to analyze (optional, for debugging)
        pix = page.get_pixmap(matrix=fitz.Matrix(300/72, 300/72))  # 300 DPI
        # pix.save(f"page_{page_num}.png")  # Uncomment to save image for manual inspection

        # Manually define text regions and content (since automatic detection isn't possible without OCR)
        # Adjust coordinates (x0, y0, x1, y1) and text based on your PDF
        text_regions = {
            "E 1/4 corner of Section(s) ___": fitz.Rect(50, 50, 200, 80),
            "Township 53 South, Range 31 East": fitz.Rect(50, 90, 150, 120)
        }

        # Add selectable text and highlights for each region
        for text, rect in text_regions.items():
            page.insert_textbox(
                rect,
                text,
                fontsize=12,
                fontname="helv",
                color=(0, 0, 0)
            )
            page.add_highlight_annot(rect)

    # Save the PDF without flattening
    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()

# Example usage
annotate_pdf("test2.pdf", "output.pdf")