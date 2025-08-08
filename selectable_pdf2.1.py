import fitz  # PyMuPDF

def annotate_pdf(input_path, output_path):
    doc = fitz.open(input_path)
    page = doc[0]

    # FreeText annotation (selectable text)
    freetext_rect = fitz.Rect(100, 100, 300, 150)
    freetext = page.add_freetext_annot(
        freetext_rect,
        "This is a selectable text annotation",
        fontsize=12,
        fontname="helv",
        fill_color=(1, 1, 0),
        text_color=(0, 0, 0),
        border_color=(0, 0, 0),    
        rich_text=True, 
        rotate=0
    )
    freetext.update()

    # Ink annotation (freehand line)
    ink_points = [[(100, 200), (150, 250), (200, 200)]]
    ink_annot = page.add_ink_annot(ink_points)
    ink_annot.set_colors(stroke=(1, 0, 0))
    ink_annot.set_border(width=2)
    ink_annot.update()

    doc.save(output_path)
    print(f"Annotations added to: {output_path}")

annotate_pdf("test1.pdf", "output.pdf")
