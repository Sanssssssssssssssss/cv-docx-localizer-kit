<p align="center">
  <img src="./docs/media/layout.webp" width="100%" alt="A transparent ruler spans two resume layouts, matching section headings and columns across languages.">
</p>

# CV Docx Localizer Kit

`cv-docx-localizer-kit` is a standalone project for translating and polishing CV or resume `.docx` files, with a strong bias toward English-to-Chinese localization that preserves structure, typography, and page layout.

It includes both:

- a reusable Codex skill
- installable Python utilities
- detailed usage docs
- basic tests

## What this project solves

CV localization is not just translation. A usable workflow has to:

- inspect DOCX paragraph and table structure before editing
- preserve dates, metrics, links, and technical terms
- localize content into professional Chinese
- polish typography conservatively
- render the final DOCX through Microsoft Word for layout QA

This project packages that workflow into a reusable engineering-style toolkit.

## Project layout

- `skills/cv-docx-localizer/`
  - Codex skill definition
  - reference rules for translation and polish
  - thin script entrypoints for skill-driven use
- `src/cv_docx_localizer/`
  - reusable Python implementation
- `tests/`
  - basic automated coverage for non-Word logic
- `docs/USAGE.md`
  - detailed setup and usage instructions

## Quick start

Install locally:

```powershell
py -m pip install -e .[dev]
```

Inspect a CV:

```powershell
cv-docx-inspect workspace\input\candidate-cv.docx
```

Render a DOCX for visual QA:

```powershell
cv-docx-render workspace\output\candidate-cv-zh.docx tmp\rendered
```

## Safety

The repository ignores working folders such as `workspace/`, `input/`, `output/`, `tmp/`, and `runs/`, so personal CV files and generated outputs stay out of version control by default.

## Detailed usage

See [docs/USAGE.md](docs/USAGE.md).

## License

The original DOCX outline extractor, its test, and the listed skill instructions and references use [MIT + NO CLAUDE (MITNC-1.0)](LICENSE). The rendering tools, PyMuPDF, and documents you process are outside this grant.
