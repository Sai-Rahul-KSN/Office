import fitz  # PyMuPDF
import easyocr
import camelot
from io import BytesIO
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as ProcessPoolExecutor, as_completed

def process_page(args):
    """
    Process one PDF page:
      1) Try native text extraction.
      2) Fallback to OCR if empty.
      3) Optionally extract tables.
      4) Return list of (page_num, words_list).
    """
    input_path, page_num, langs, extract_tables = args
    doc = fitz.open(input_path)
    page = doc[page_num]
    doc.close()

    # 1) Native text
    native_text = page.get_text().strip()
    if native_text:
        words = page.get_text("words")
    else:
        # 2) OCR fallback
        reader = easyocr.Reader(langs, gpu=False)
        pix = page.get_pixmap(dpi=200)
        img = Image.open(BytesIO(pix.tobytes("png")))
        ocr_out = reader.readtext(img)
        words = []
        for i, (bbox, txt, _) in enumerate(ocr_out):
            xs = [pt[0] for pt in bbox]
            ys = [pt[1] for pt in bbox]
            x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
            words.append((x0, y0, x1, y1, txt))

    # 3) Table extraction
    tables = []
    if extract_tables:
        # Camelot needs the PDF file, so we run per-page with flavor='stream'
        # Note: you can also use 'lattice' for bordered tables
        table_list = camelot.read_pdf(input_path, pages=str(page_num+1), flavor='stream')
        for tbl in table_list:
            # get bounding boxes of all cells for annotation
            for r, row in enumerate(tbl.cells):
                for c, cell in enumerate(row):
                    x0, y0, x1, y1 = cell.x1, cell.y1, cell.x2, cell.y2
                    # you might want to annotate cell.text here
                    tables.append((x0, y0, x1, y1, cell.text))

    # Merge words + tables (tables last)
    return page_num, words + tables

def annotate_pdf(
    input_pdf_path: str,
    output_pdf_path: str,
    langs: list = ['en'],
    extract_tables: bool = True,
    max_workers: int = 4
):
    doc = fitz.open(input_pdf_path)

    # Prepare arguments for each page
    page_args = [
        (input_pdf_path, i, langs, extract_tables)
        for i in range(len(doc))
    ]

    # Process pages in parallel
    results = []
    with ProcessPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(process_page, args) for args in page_args]
        for fut in as_completed(futures):
            results.append(fut.result())

    # Annotate pages in main process
    for page_num, words in results:
        page = doc[page_num]
        for i, w in enumerate(words):
            x0, y0, x1, y1, txt = w[:5]
            rect = fitz.Rect(x0, y0, x1, y1) + (0, -10, 0, -10)
            page.add_textfield(
                name=f"f{page_num}_{i}",
                value=txt,
                rect=rect,
                font="helv",
                fontsize=8,
                color=(0, 0, 0),
                fill=(1, 1, 0),
            )

    doc.save(output_pdf_path, garbage=4, deflate=True)
    doc.close()

if __name__ == "__main__":
    annotate_pdf(
        "test2.pdf",
        "output.pdf",
        langs=['en', 'es', 'fr'],     # support English, Spanish, French
        extract_tables=True,          # enable table extraction
        max_workers=4                 # adjust to your CPU cores
    )
