from pdf_annotate import PdfAnnotator, Location, Appearance

# Create an annotator for the input PDF
annotator = PdfAnnotator("test1.pdf")

# Add a text annotation
annotator.add_annotation(
    "text",
    Location(x1=100, y1=100, x2=300, y2=150, page=0),
    Appearance(text="This is a text annotation")
)

# Add an ink annotation (freehand drawing)
points = [(100, 100), (150, 150), (200, 100)]
annotator.add_annotation(
    "ink",
    Location(points=points, page=0),
    Appearance(stroke_color=(1, 0, 0), stroke_width=2)
)

# Write the annotated PDF
annotator.write("output.pdf")