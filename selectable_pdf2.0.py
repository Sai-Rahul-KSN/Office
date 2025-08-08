import fitz  # PyMuPDF

def annotate_pdf(input_path, output_path):
    # Open the input PDF
    doc = fitz.open(input_path)
    
    # Get the first page
    page = doc[0]

    # === 1. Add a FreeText Annotation (Selectable Text Block) ===
    freetext_rect = fitz.Rect(100, 100, 300, 150)
    freetext = page.add_freetext_annot(
        freetext_rect,
        "This is a selectable text annotation",
        fontsize=12,
        fontname="helv",  # Helvetica
        fill_color=(1, 1, 0),  # Yellow background
        text_color=(0, 0, 0),  # Black text
        border_color=(0, 0, 0),  # Black border
        rotate=0
    )
    freetext.update()

    # === 2. Add an Ink Annotation (Freehand Line) ===
    ink_points = [[(100, 200), (150, 250), (200, 200)]]
    ink_annot = page.add_ink_annot(ink_points)
    ink_annot.set_colors(stroke=(1, 0, 0))  # Red stroke
    ink_annot.set_border(width=2)
    ink_annot.update()

    # Save the output
    doc.save(output_path)
    print(f"Annotations added to: {output_path}")

# Run the function
annotate_pdf("test1.pdf", "output.pdf")
