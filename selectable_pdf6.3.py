import fitz    # PyMuPDF
import easyocr
import numpy as np
from io import BytesIO
from PIL import Image

def extract_words_from_page(pdf_path, page_num, langs):
    doc = fitz.open(pdf_path)
    page = doc[page_num]

    words = page.get_text("words")
    if not words:
        reader = easyocr.Reader(langs, gpu=False)
        pix = page.get_pixmap(dpi=200)
        img = Image.open(BytesIO(pix.tobytes("png")))
        img_np = np.array(img)
        ocr_out = reader.readtext(img_np)
        words = [
            (
                min(pt[0] for pt in bbox),
                min(pt[1] for pt in bbox),
                max(pt[0] for pt in bbox),
                max(pt[1] for pt in bbox),
                txt
            )
            for bbox, txt, _ in ocr_out
        ]

    doc.close()
    return words

def annotate_pdf(pdf_in, pdf_out, langs=['en']):
    # 1) Extract every page’s words
    doc = fitz.open(pdf_in)
    all_words = [extract_words_from_page(pdf_in, i, langs) for i in range(len(doc))]

    # 2) “Stamp” text on each page
    for page_num, words in enumerate(all_words):
        page = doc[page_num]
        for i, (x0, y0, x1, y1, txt) in enumerate(words):
            # position text just above the original word
            insert_point = fitz.Point(x0, y0 - 5)
            page.insert_text(
                insert_point,
                txt,
                fontname="helv",
                fontsize=8,
                fill=(0, 0, 0),
            )
    # 3) Save
    doc.save(pdf_out, garbage=4, deflate=True)
    doc.close()

if __name__ == "__main__":
    annotate_pdf(
        r"C:\Users\sk23dg\Desktop\Scalable_pdf\test1.pdf",
        r"C:\Users\sk23dg\Desktop\Scalable_pdf\output.pdf",
        langs=['en', 'es']
    )
