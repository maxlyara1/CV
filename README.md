# Maksim Lyara - Curriculum Vitae (EN / RU)

**ML / AI Systems Engineer** - Production AI Agents, Hybrid & Multimodal RAG, Applied ML, Time-Series Optimization, and Local LLM Inference.

**Direct PDFs:** [English CV (1-page PDF)](./Lyara_MLE_CV_EN.pdf) | [Russian CV (1-page PDF)](./Lyara_MLE_CV.pdf)

## Documents / Документы

| Version / Версия | Lang | Pages | PDF | Markdown | LaTeX | Target Roles / Назначение |
| --- | --- | --- | --- | --- | --- | --- |
| **AI / LLM Systems Flagship (EN)** | EN | 1 | [Lyara_MLE_CV_EN.pdf](./Lyara_MLE_CV_EN.pdf) | [Lyara_MLE_CV_EN.md](./Lyara_MLE_CV_EN.md) | [Lyara_MLE_CV_EN.tex](./Lyara_MLE_CV_EN.tex) | Global / EU / US 1-page ATS submissions for ML / AI Systems & LLM roles |
| **AI / LLM Systems Flagship (RU)** | RU | 1 | [Lyara_MLE_CV.pdf](./Lyara_MLE_CV.pdf) | [Lyara_MLE_CV_RU.md](./Lyara_MLE_CV_RU.md) | [Lyara_MLE_CV.tex](./Lyara_MLE_CV.tex) | РФ BigTech и продуктовые команды: ML / AI Systems, LLM / Agents / RAG |

Both CVs share a single typographic and ATS-hygiene preamble ([cv_common.tex](./cv_common.tex)) built on `IBM Plex Sans` with literal `U+0020` word spacing, non-detaching right-aligned dates, and zero hyphenation splits.

## Build & Verification / Сборка и проверка

Requires TeX Live `lualatex` (`LuaHBTeX`), `IBM Plex Sans` OpenType fonts, `poppler` (`pdftotext`, `pdffonts`, `pdftoppm`), and Python 3 (`pypdf`, `pdfminer.six`, `PyMuPDF`, `pdfplumber`, `Pillow`, `numpy`).

```bash
# Build both flagship PDFs (2-pass LuaLaTeX via cv_common.tex)
make all

# Build an individual version
make en        # Lyara_MLE_CV_EN.pdf
make ru        # Lyara_MLE_CV.pdf

# Run 6-parser ATS parity, font, hyperlink, and layout checks on both PDFs
make verify

# Clean LaTeX build artifacts
make clean
```

`make verify` runs [scripts/verify_ats.py](./scripts/verify_ats.py) across 6 PDF extractors (`pdftotext`, `pdftotext -layout`, `pypdf`, `pdfminer`, `PyMuPDF`, `pdfplumber`) verifying `0.0%` word-count spread, zero fused tokens, zero detached dates, zero hyphenation breaks, intact hyperlinks, embedded Unicode fonts, and exact 1-page layouts.

## Contacts / Контакты

- **Location:** Remote (Worldwide) / Moscow | Москва (удаленно / гибрид)
- **LinkedIn:** [linkedin.com/in/maksim-lyara-4b6441319](https://www.linkedin.com/in/maksim-lyara-4b6441319/)
- **GitHub:** [github.com/maxlyara1](https://github.com/maxlyara1)
- **Email:** [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com)
- **Telegram:** [@maxlyara1](https://t.me/maxlyara1)
- **Phone:** +7 (911) 960-08-66
