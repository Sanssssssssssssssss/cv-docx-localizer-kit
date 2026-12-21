---
name: cv-docx-localizer
license: See LICENSE for the scope of MITNC-1.0
description: Translate and polish CV or resume `.docx` files into professional Chinese deliverables while preserving document structure, emphasis, tables, and page layout. Use when Codex needs to localize an English CV, tighten Chinese resume wording, inspect DOCX paragraph/table structure before editing, render a DOCX through Microsoft Word for visual QA, or produce a refined translated copy instead of overwriting the source file.
---

# CV Docx Localizer

## Overview

Treat CV localization as one workflow with three equally important goals: preserve factual fidelity, preserve layout fidelity, and improve recruiter-facing polish. Use the bundled scripts to inspect or render the document, then make the translation and typography changes manually and conservatively.

## Workflow

### 1. Inspect the source document

Start by understanding the original DOCX before editing it.

- Run `scripts/extract_docx_outline.py <file.docx>` to list paragraph indexes, styles, text, and tables.
- Add `--runs` when you need to inspect bold, italic, underline, tabs, or other run-level formatting.
- If Microsoft Word is available, run `scripts/render_docx_with_word.py <file.docx> <output_dir>` to render the source for visual review before touching content.
- Identify whether the CV relies on plain paragraphs, tab-aligned lines, tables, or a mix.

### 2. Translate with strict alignment

Keep the translated version aligned to the original structure.

- Preserve section order, chronology, dates, numbers, names, employers, universities, links, and technical claims exactly unless the user asks for substantive rewriting.
- Keep high-signal technical terms in English when translation would reduce precision. Read [references/translation-rules.md](references/translation-rules.md) for the term-handling rules.
- Prefer creating a new output file instead of overwriting the source document.
- Preserve paragraph count and table structure when possible; this keeps the layout stable and reduces pagination drift.
- When replacing content inside an existing paragraph, keep tabs and right-aligned date patterns intact if the original document uses them.

### 3. Polish the layout conservatively

Improve the document so it feels production-ready without turning it into a different design.

- Normalize Chinese typography, heading hierarchy, spacing rhythm, and table readability.
- Reduce noisy emphasis. Keep bold, italic, underline, and accent color only where they help scanning.
- Tighten long translated lines that would otherwise cause wrapping or page creep.
- Use [references/polish-checklist.md](references/polish-checklist.md) when deciding what to refine.

### 4. Run visual QA

Always verify the edited document visually before delivery.

- Render the translated DOCX with `scripts/render_docx_with_word.py`.
- Compare the translated output against the source page count and the general visual density.
- Check headers, contact lines, section separators, table fit, bullet indentation, date alignment, and page breaks.
- Fix overflow, clipped text, or awkward wrapping and re-render.

### 5. Deliver clean outputs

- Save the final document under a stable, descriptive filename such as `output/doc/<name>_zh.docx` or `output/doc/<name>_zh_polished.docx`.
- Keep intermediate render outputs in a temp directory.
- Clean up temporary files when the task is complete unless the user wants to keep them.

## References

- Read [references/translation-rules.md](references/translation-rules.md) when translating or localizing CV content.
- Read [references/polish-checklist.md](references/polish-checklist.md) when improving visual presentation or performing final QA.

## Scripts

### `scripts/extract_docx_outline.py`

Inspect paragraph and table structure before editing.

```bash
py scripts/extract_docx_outline.py path/to/file.docx
py scripts/extract_docx_outline.py path/to/file.docx --runs
```

### `scripts/render_docx_with_word.py`

Export a DOCX to PDF through Microsoft Word and render each page to PNG for visual inspection.

```bash
py scripts/render_docx_with_word.py path/to/file.docx tmp/rendered-pages
```

Use this only on machines with Microsoft Word installed.
