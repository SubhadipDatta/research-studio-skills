"""Inventory local documents. Text extraction never certifies complete reading."""
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path


def recognize(image, language):
    """Run a local Tesseract process with a bounded wait and no shell."""
    import io
    if not shutil.which("tesseract"):
        raise RuntimeError("Local Tesseract required for --ocr")
    buf = io.BytesIO()
    image.save(buf, format="PNG")
    r = subprocess.run(["tesseract", "stdin", "stdout", "-l", language],
                       input=buf.getvalue(), capture_output=True, timeout=90, check=True)
    return r.stdout.decode("utf-8", errors="replace")


def inspect(path, ocr=False, language="eng"):
    """Return a locator-preserving manifest. Unsupported formats raise ValueError."""
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    result = dict(file=path.name, sha256=digest, coverage="unverified", units=[])
    units = result["units"]
    suffix = path.suffix.lower()
    if suffix == ".pdf":
        import pdfplumber
        with pdfplumber.open(path) as doc:
            result["expected_pages"] = len(doc.pages)
            for i, page in enumerate(doc.pages, 1):
                row = dict(page=i, text="", review="pending")
                units.append(row)
                try:
                    row.update(text=page.extract_text() or "", images=len(page.images),
                               tables=page.extract_tables(), vectors=len(page.curves)+len(page.lines))
                    sparse = len(row["text"].strip()) < 40
                    row["sparse"] = sparse
                    if sparse and ocr:
                        row["ocr_text"] = recognize(page.to_image(resolution=240).original, language)
                except Exception as exc:
                    row["error"] = type(exc).__name__ + " during extraction or OCR"
                finally:
                    page.close()
    elif suffix == ".docx":
        from docx import Document
        doc = Document(path)
        result["inline_shapes"] = len(doc.inline_shapes)
        result["scope"] = "Main body paragraphs and top-level tables only"
        for i, para in enumerate(doc.paragraphs, 1):
            units.append(dict(paragraph=i, text=para.text, review="pending"))
        for i, table in enumerate(doc.tables, 1):
            cells = [[cell.text for cell in row.cells] for row in table.rows]
            units.append(dict(table=i, cells=cells, review="pending"))
    elif suffix == ".xlsx":
        from openpyxl import load_workbook
        result["scope"] = "Cell values and formulas, no calculation, rendering or macro execution"
        wb = load_workbook(path, read_only=True, data_only=False, keep_links=False)
        try:
            for sheet in wb.worksheets:
                rows = []
                if (sheet.max_row or 0)*(sheet.max_column or 0) > 250000:
                    raise ValueError("Use a streaming reader for sheets above 250000 cells")
                for i, row in enumerate(sheet.iter_rows(values_only=True), 1):
                    if i*len(row) > 250000:
                        raise ValueError("Worksheet exceeds inventory limit")
                    rows.append([v if v is None or isinstance(v, (int, float, str))
                                 else str(v) for v in row])
                units.append(dict(sheet=sheet.title, state=sheet.sheet_state,
                                  rows=rows, review="pending"))
        finally:
            wb.close()
    elif suffix == ".pptx":
        from pptx import Presentation
        deck = Presentation(path)
        result["scope"] = "Top-level text, tables, chart and shape inventory, speaker notes"
        for number, slide in enumerate(deck.slides, 1):
            objects = []
            for shape in slide.shapes:
                item = dict(name=shape.name, kind=str(shape.shape_type))
                if shape.has_text_frame:
                    item["text"] = shape.text
                if shape.has_table:
                    item["cells"] = [[c.text for c in row.cells] for row in shape.table.rows]
                if shape.has_chart:
                    item["chart"] = str(shape.chart.chart_type)
                objects.append(item)
            notes = slide.notes_slide.notes_text_frame if slide.has_notes_slide else None
            units.append(dict(slide=number, shapes=objects, notes=notes.text if notes else "",
                              review="pending"))
    elif suffix in {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".webp"}:
        from PIL import Image, ImageSequence
        with Image.open(path) as image:
            for i, frame in enumerate(ImageSequence.Iterator(image), 1):
                row = dict(frame=i, dimensions=frame.size, review="pending")
                if ocr:
                    row["ocr_text"] = recognize(frame, language)
                units.append(row)
    elif suffix in {".txt", ".md", ".csv", ".py", ".js", ".ts", ".json", ".r"}:
        lines = path.read_text(encoding="utf-8-sig").splitlines()
        for i in range(0, len(lines), 100):
            units.append(dict(first_line=i+1, last_line=min(i+100, len(lines)),
                              text="\n".join(lines[i:i+100]), review="pending"))
    else:
        raise ValueError("Unsupported file type. Use an appropriate local reader.")
    return result


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("input", type=Path)
    p.add_argument("--output", type=Path, required=True)
    p.add_argument("--ocr", action="store_true")
    p.add_argument("--language", default="eng")
    a = p.parse_args()
    data = inspect(a.input, a.ocr, a.language)
    with a.output.open("x", encoding="utf-8") as out:
        json.dump(data, out, indent=2, ensure_ascii=False)
    if any("error" in unit for unit in data["units"]):
        raise SystemExit("Partial extraction. Inspect the inventory for failed pages.")
