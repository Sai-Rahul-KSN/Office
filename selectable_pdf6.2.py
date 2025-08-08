import fitz    # PyMuPDF
import easyocr
import numpy as np
from io import BytesIO
from PIL import Image

def extract_words_from_page(input_pdf_path, page_num, langs):
    """
    Open the PDF, pull out all the words (native or via OCR),
    then close the doc before returning.
    """
    doc = fitz.open(input_pdf_path)
    page = doc[page_num]

    # 1) Try native text extraction
    words = page.get_text("words")
    if not words:
        # 2) Fallback to OCR
        reader = easyocr.Reader(langs, gpu=False)
        pix = page.get_pixmap(dpi=200)
        img = Image.open(BytesIO(pix.tobytes("png")))

        # --- NEW: convert PIL Image to NumPy array ---
        img_np = np.array(img)
        ocr_out = reader.readtext(img_np)

        words = []
        for i, (bbox, txt, _) in enumerate(ocr_out):
            xs = [pt[0] for pt in bbox]
            ys = [pt[1] for pt in bbox]
            x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
            words.append((x0, y0, x1, y1, txt))

    doc.close()
    return words

def annotate_pdf(input_pdf_path, output_pdf_path, langs=['en']):
    # 1) First pass: extract all words for every page
    doc = fitz.open(input_pdf_path)
    all_pages_words = []
    for i in range(len(doc)):
        words = extract_words_from_page(input_pdf_path, i, langs)
        all_pages_words.append(words)

    # 2) Second pass: annotate each page
    for page_num, words in enumerate(all_pages_words):
        page = doc[page_num]
        for i, w in enumerate(words):
            x0, y0, x1, y1, txt = w
            rect = fitz.Rect(x0, y0, x1, y1) + (0, -10, 0, -10)
            page.add_textfield(
                name=f"field_{page_num}_{i}",
                value=txt,
                rect=rect,
                font="helv",
                fontsize=8,
                color=(0, 0, 0),
                fill=(1, 1, 0),
            )

    # 3) Save and close
    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()

if __name__ == "__main__":
    annotate_pdf(
        "C:/Users/sk23dg/Desktop/Scalable_pdf/test2.pdf",
        "C:/Users/sk23dg/Desktop/Scalable_pdf/output.pdf",
        langs=['en', 'es']   # add any EasyOCR-supported languages here
    )
