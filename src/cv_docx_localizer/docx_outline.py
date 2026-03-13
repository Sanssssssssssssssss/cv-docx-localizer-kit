from __future__ import annotations

import argparse
import sys
from pathlib import Path
from zipfile import ZipFile

from docx import Document
from lxml import etree


NS = {
    "w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
    "m": "http://schemas.openxmlformats.org/officeDocument/2006/math",
}


def paragraph_texts(docx_path: Path) -> list[str]:
    with ZipFile(docx_path) as zf:
        root = etree.fromstring(zf.read("word/document.xml"))
    paragraphs = root.xpath("//w:body/w:p", namespaces=NS)
    texts = []
    for paragraph in paragraphs:
        text = "".join(paragraph.xpath(".//w:t/text() | .//m:t/text()", namespaces=NS))
        texts.append(text)
    return texts


def build_outline(docx_path: Path, include_runs: bool = False) -> list[str]:
    doc = Document(docx_path)
    texts = paragraph_texts(docx_path)

    lines = [f"FILE {docx_path}", f"PARAGRAPHS {len(doc.paragraphs)}"]
    for idx, para in enumerate(doc.paragraphs):
        text = texts[idx].replace("\t", "\\t")
        if not text.strip():
            continue
        lines.append(f"{idx:03d} | {para.style.name} | {text}")
        if include_runs:
            for run_idx, run in enumerate(para.runs):
                if not run.text:
                    continue
                flags = []
                if run.bold:
                    flags.append("bold")
                if run.italic:
                    flags.append("italic")
                if run.underline:
                    flags.append("underline")
                flag_text = ",".join(flags) if flags else "plain"
                lines.append(f"    run{run_idx}: {run.text!r} [{flag_text}]")

    lines.append(f"TABLES {len(doc.tables)}")
    for table_idx, table in enumerate(doc.tables):
        lines.append(f"TABLE {table_idx} rows={len(table.rows)} cols={len(table.columns)}")
        for row_idx, row in enumerate(table.rows):
            values = [cell.text.replace("\n", " / ") for cell in row.cells]
            lines.append(f"  R{row_idx}: " + " || ".join(values))
    return lines


def main() -> None:
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

    parser = argparse.ArgumentParser(description="Inspect DOCX paragraph and table structure.")
    parser.add_argument("docx_path", help="Path to the DOCX file")
    parser.add_argument("--runs", action="store_true", help="Show run-level formatting details")
    args = parser.parse_args()

    docx_path = Path(args.docx_path)
    if not docx_path.exists():
        raise SystemExit(f"Missing file: {docx_path}")

    for line in build_outline(docx_path, include_runs=args.runs):
        print(line)


if __name__ == "__main__":
    main()
