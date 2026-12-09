# Maksim Lyara - Curriculum Vitae (RU / EN)

**ML / AI Systems Engineer** - Multi-Agent LLM Systems, Hybrid RAG, Production ML, Mathematical Optimization, and Local LLM Inference.

## Documents / Документы

| Version / Версия | Lang | Pages | PDF | Markdown | LaTeX | Target Roles / Назначение |
| --- | --- | --- | --- | --- | --- | --- |
| **AI / LLM Systems Flagship (RU)** | RU | 1 | [Lyara_MLE_CV.pdf](./Lyara_MLE_CV.pdf) | [Lyara_MLE_CV_RU.md](./Lyara_MLE_CV_RU.md) | [Lyara_MLE_CV.tex](./Lyara_MLE_CV.tex) | РФ BigTech и продуктовые команды: ML / AI Systems, LLM / Agents / RAG |
| **AI / LLM Systems Flagship (EN)** | EN | 1 | [Lyara_MLE_CV_EN.pdf](./Lyara_MLE_CV_EN.pdf) | [Lyara_MLE_CV_EN.md](./Lyara_MLE_CV_EN.md) | [Lyara_MLE_CV_EN.tex](./Lyara_MLE_CV_EN.tex) | Global / EU / US 1-page ATS submissions for ML / AI Systems & LLM roles |

Both CVs share a single typographic and ATS-hygiene preamble ([cv_common.tex](./cv_common.tex)) built on `IBM Plex Sans` with literal `U+0020` word spacing, non-detaching right-aligned dates, and zero hyphenation splits.

## Build & Verification / Сборка и проверка

Requires TeX Live `lualatex` (`LuaHBTeX`), `IBM Plex Sans` OpenType fonts, `poppler` (`pdftotext`, `pdffonts`, `pdftoppm`), and Python 3 (`pypdf`, `pdfminer.six`, `PyMuPDF`, `pdfplumber`, `Pillow`, `numpy`).

```bash
# Build both flagship PDFs (2-pass LuaLaTeX via cv_common.tex)
make all

# Build an individual version
make ru        # Lyara_MLE_CV.pdf
make en        # Lyara_MLE_CV_EN.pdf

# Run 6-parser ATS parity, font/link, NDA, and EU-hygiene checks on both PDFs
make verify

# Clean LaTeX build artifacts
make clean
```

`make verify` runs [scripts/verify_ats.py](./scripts/verify_ats.py) across 6 PDF extractors (`pdftotext`, `pdftotext -layout`, `pypdf`, `pdfminer`, `PyMuPDF`, `pdfplumber`) verifying `0.0%` word-count spread, zero fused tokens, zero detached dates, zero hyphenation breaks, intact hyperlinks, embedded Unicode fonts, exact 1-page layouts, and NDA/EU hygiene.

## Contacts / Контакты

- **Location:** Moscow (Open to Relocation) / Москва
- **LinkedIn:** [linkedin.com/in/maksim-lyara-4b6441319](https://www.linkedin.com/in/maksim-lyara-4b6441319/)
- **GitHub:** [github.com/maxlyara1](https://github.com/maxlyara1)
- **Email:** [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com)
- **Telegram:** [@maxlyara1](https://t.me/maxlyara1)
- **Phone:** +7 (911) 960-08-66
