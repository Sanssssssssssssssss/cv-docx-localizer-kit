# Usage Guide

This project is designed for one specific class of tasks: translating and polishing CV or resume `.docx` files without breaking structure or layout.

## 1. Install

From the project root:

```powershell
py -m pip install -e .[dev]
```

If you only need the runtime tools:

```powershell
py -m pip install -e .
```

## 2. Keep personal files out of git

Put working files under ignored folders such as:

- `workspace/`
- `input/`
- `output/`
- `tmp/`

The repository ignores those folders by default, so your personal CV files and generated outputs do not get committed accidentally.

## 3. Inspect a source CV

Use the CLI:

```powershell
cv-docx-inspect workspace\input\candidate-cv.docx
cv-docx-inspect workspace\input\candidate-cv.docx --runs
```

This reveals:

- paragraph order
- paragraph styles
- visible text
- table contents
- optional run-level emphasis

## 4. Translate and localize

Recommended workflow:

1. Inspect the source structure.
2. Create a new translated copy instead of editing the source in place.
3. Preserve section order, dates, metrics, links, company names, and technical terms.
4. Keep high-signal engineering terms in English where that improves precision.
5. Shorten long translated lines before shrinking fonts.

For rules, read:

- `skills/cv-docx-localizer/references/translation-rules.md`
- `skills/cv-docx-localizer/references/polish-checklist.md`

## 5. Render and QA

On Windows with Microsoft Word installed:

```powershell
cv-docx-render workspace\output\candidate-cv-zh.docx tmp\rendered
```

This writes:

- a PDF exported through Microsoft Word
- one PNG per page for visual review

Use the render output to check page count, table fit, line wrapping, header balance, and date alignment.

## 6. Use the Codex skill

The reusable skill lives at:

`skills/cv-docx-localizer/`

If you want to install it into your Codex skills directory later, copy that folder into your `$CODEX_HOME/skills` location or use your preferred install flow.

## 7. Run tests

```powershell
pytest
```
