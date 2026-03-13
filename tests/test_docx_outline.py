from pathlib import Path

from docx import Document

from cv_docx_localizer.docx_outline import build_outline


def test_build_outline_includes_paragraphs_and_tables(tmp_path: Path) -> None:
    path = tmp_path / "sample.docx"
    doc = Document()
    doc.add_paragraph("Sample Heading")
    table = doc.add_table(rows=1, cols=2)
    table.cell(0, 0).text = "Key"
    table.cell(0, 1).text = "Value"
    doc.save(path)

    lines = build_outline(path)

    assert any("Sample Heading" in line for line in lines)
    assert any("TABLES 1" == line for line in lines)
    assert any("R0: Key || Value" in line for line in lines)
