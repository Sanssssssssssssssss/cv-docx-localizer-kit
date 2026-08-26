# Repository guidance

## Scope

This repository provides a Python toolkit and Codex skill for translating and polishing CV DOCX files while preserving document structure and page layout.

## Implementation

- Inspect paragraph, run, table, style, section, header, footer, field, and hyperlink behavior before changing document transformations.
- Make the smallest correct change and reuse the implementation under `src/cv_docx_localizer/`; skill scripts should remain thin entry points.
- Preserve dates, metrics, links, technical terms, and intentional formatting.
- Keep Word automation optional and Windows-specific; non-Word logic must remain testable on other platforms.
- Close documents and Word processes reliably on both success and failure paths.

## Validation

- Install with `py -m pip install -e ".[dev]"`.
- Run `pytest`.
- Use synthetic DOCX fixtures for automated tests.
- For Word rendering changes, render a synthetic sample and visually inspect every output page for clipping, overflow, missing content, font substitution, and accidental page-count changes.

## Privacy

- Never commit personal CVs, candidate names, contact details, generated PDFs, rendered page images, working directories, or document metadata copied from real users.
- Keep `workspace/`, `input/`, `output/`, `tmp/`, and `runs/` out of version control.

## Code Review Rules

- Flag transformations that lose or reorder document content, links, dates, metrics, tables, or section structure.
- Flag layout-affecting changes without rendered-page evidence when the behavior depends on Microsoft Word.
- Flag any fixture, log, output, or metadata containing real candidate information; replace it with synthetic data.

## Commits

- Use a focused branch and Conventional Commits.
