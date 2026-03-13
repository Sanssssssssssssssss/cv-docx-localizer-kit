from __future__ import annotations

import argparse
from pathlib import Path

import fitz
import pythoncom
import win32com.client


def export_pdf(docx_path: Path, pdf_path: Path) -> int:
    pythoncom.CoInitialize()
    word = win32com.client.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    doc = None
    try:
        doc = word.Documents.Open(str(docx_path.resolve()))
        pages = int(doc.ComputeStatistics(2))
        doc.SaveAs2(str(pdf_path.resolve()), FileFormat=17)
        return pages
    finally:
        if doc is not None:
            doc.Close(False)
        word.Quit()
        pythoncom.CoUninitialize()


def render_pages(pdf_path: Path, output_dir: Path) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    pdf = fitz.open(pdf_path)
    try:
        for idx, page in enumerate(pdf):
            pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
            pix.save(output_dir / f"page-{idx + 1}.png")
    finally:
        pdf.close()


def render_docx(docx_path: Path, output_dir: Path) -> tuple[int, Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = output_dir / f"{docx_path.stem}.pdf"
    pages = export_pdf(docx_path, pdf_path)
    render_pages(pdf_path, output_dir)
    return pages, pdf_path


def main() -> None:
    parser = argparse.ArgumentParser(description="Render DOCX pages through Microsoft Word.")
    parser.add_argument("docx_path", help="Path to DOCX file")
    parser.add_argument("output_dir", help="Directory to store PDF and PNG renders")
    args = parser.parse_args()

    docx_path = Path(args.docx_path)
    output_dir = Path(args.output_dir)
    if not docx_path.exists():
        raise SystemExit(f"Missing file: {docx_path}")

    pages, pdf_path = render_docx(docx_path, output_dir)
    print(f"pages={pages}")
    print(f"pdf={pdf_path}")


if __name__ == "__main__":
    main()
