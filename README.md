<p align="center">
  <img src="./docs/media/wordmark.svg" width="349" alt="">
</p>

<h1 align="center">CV Docx Localizer Kit</h1>

<p align="center">
  <img src="./docs/media/layout.webp" width="100%" alt="A transparent ruler spans two resume layouts, matching section headings and columns across languages.">
</p>

<p align="center">
  <strong>Translate an English CV into Chinese and check the fit in Word.</strong><br>
  Inspect the DOCX first, then review the translated copy as a PDF and one PNG per page.
</p>

<p align="center">
  <a href="#quick-start"><strong>Quick start</strong></a> &nbsp;·&nbsp; <a href="./skills/cv-docx-localizer/SKILL.md">Codex skill</a> &nbsp;·&nbsp; <a href="./docs/USAGE.md">Usage guide</a>
</p>

## Quick start

From the repository root, install the Python tools with Python 3.11 or later.

```powershell
py -m pip install -e .[dev]
```

Inspect the source paragraphs, styles and tables. Add `--runs` to see which words carry emphasis.

```powershell
cv-docx-inspect workspace\input\candidate-cv.docx
```

Translate into a new file with the [Codex skill](skills/cv-docx-localizer/SKILL.md). On Windows with Microsoft Word installed, render that copy for review.

```powershell
cv-docx-render workspace\output\candidate-cv-zh.docx tmp\rendered
```

## What this project solves

English and Chinese text wrap differently. A job title that spills onto a second line can shift every date below it. Compare the rendered pages with the original and shorten the wording before changing the type size. Keep the section order, dates, metrics, links and technical terms intact.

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

## Safety

The repository ignores working folders such as `workspace/`, `input/`, `output/`, `tmp/`, and `runs/`, so personal CV files and generated outputs stay out of version control by default.

## Detailed usage

See [docs/USAGE.md](docs/USAGE.md).

## License

The original DOCX outline extractor, its test, and the listed skill instructions and references use [MIT + NO CLAUDE (MITNC-1.0)](LICENSE). The rendering tools, PyMuPDF, and documents you process are outside this grant.
