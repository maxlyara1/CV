# Maksim Lyara - Curriculum Vitae Suite (RU / EN)

**ML / AI Systems Engineer & Data Scientist** - Multi-Agent LLM Systems, Hybrid RAG, Demand Forecasting, Mathematical Optimization, and Production ML.

## Documents / Документы

| Track / Назначение | Lang | Pages | PDF | Markdown | LaTeX | Best Use / Когда отправлять |
| --- | --- | --- | --- | --- | --- | --- |
| **Track A: AI / LLM Systems (RU)** | RU | 1 | [Lyara_MLE_CV.pdf](./Lyara_MLE_CV.pdf) | [Lyara_MLE_CV_RU.md](./Lyara_MLE_CV_RU.md) | [Lyara_MLE_CV.tex](./Lyara_MLE_CV.tex) | РФ BigTech / продуктовые команды: MLE, AI Systems, LLM / RAG / Agents |
| **Track A: AI / LLM Systems (EN)** | EN | 1 | [Lyara_MLE_CV_EN.pdf](./Lyara_MLE_CV_EN.pdf) | [Lyara_MLE_CV_EN.md](./Lyara_MLE_CV_EN.md) | [Lyara_MLE_CV_EN.tex](./Lyara_MLE_CV_EN.tex) | Global / US / EU 1-page ATS submissions for ML / AI Systems & LLM roles |
| **Track B: DS / Forecasting & Optimization (RU)** | RU | 1 | [Lyara_DS_CV.pdf](./Lyara_DS_CV.pdf) | [Lyara_DS_CV_RU.md](./Lyara_DS_CV_RU.md) | [Lyara_DS_CV.tex](./Lyara_DS_CV.tex) | РФ Data Science / Applied ML: прогнозирование спроса, оптимизация, временные ряды |
| **Track B: Applied ML / Forecasting (EN)** | EN | 1 | [Lyara_DS_CV_EN.pdf](./Lyara_DS_CV_EN.pdf) | [Lyara_DS_CV_EN.md](./Lyara_DS_CV_EN.md) | [Lyara_DS_CV_EN.tex](./Lyara_DS_CV_EN.tex) | Global Supply Chain, Applied ML & Systems roles (Forecasting, Optimization, MLX/LLM) |
| **Track C: EU / UK 2-Page Master (EN)** | EN | 2 | [Lyara_MLE_CV_EU_2p.pdf](./Lyara_MLE_CV_EU_2p.pdf) | [Lyara_MLE_CV_EU_2p.md](./Lyara_MLE_CV_EU_2p.md) | [Lyara_MLE_CV_EU_2p.tex](./Lyara_MLE_CV_EU_2p.tex) | EU / UK hiring managers & Senior/Staff deep-dives (full architecture + R&D scope) |

All 5 CVs share a single typographic and ATS-hygiene preamble ([cv_common.tex](./cv_common.tex)) built on `IBM Plex Sans` with literal `U+0020` word spacing, non-detaching right-aligned dates, and zero hyphenation splits.

## Build & Verification / Сборка и проверка

Requires TeX Live `lualatex` (`LuaHBTeX`), `IBM Plex Sans` OpenType fonts, `poppler` (`pdftotext`, `pdffonts`, `pdftoppm`), and Python 3 (`pypdf`, `pdfminer.six`, `PyMuPDF`, `pdfplumber`, `Pillow`, `numpy`).

```bash
# Build all 5 PDFs (2-pass LuaLaTeX via cv_common.tex)
make all

# Build individual tracks
make mle-ru    # Lyara_MLE_CV.pdf
make mle-en    # Lyara_MLE_CV_EN.pdf
make ds-ru     # Lyara_DS_CV.pdf
make ds-en     # Lyara_DS_CV_EN.pdf
make eu-2p     # Lyara_MLE_CV_EU_2p.pdf

# Run 6-parser ATS parity, font/link, NDA, and EU-hygiene checks on all 5 PDFs
make verify

# Clean LaTeX build artifacts
make clean
```

`make verify` executes [scripts/verify_ats.py](./scripts/verify_ats.py) across 6 PDF extractors (`pdftotext`, `pdftotext -layout`, `pypdf`, `pdfminer`, `PyMuPDF`, `pdfplumber`) verifying `0.0%` word-count spread, zero fused tokens, zero detached dates, zero hyphenation breaks, intact hyperlinks, embedded Unicode fonts, exact page counts, and NDA/EU hygiene.

## Contacts / Контакты

- **Location:** Moscow (Open to EU / UK Relocation) / Москва
- **LinkedIn:** [linkedin.com/in/maksim-lyara-4b6441319](https://www.linkedin.com/in/maksim-lyara-4b6441319/)
- **GitHub:** [github.com/maxlyara1](https://github.com/maxlyara1)
- **Email:** [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com)
- **Telegram:** [@maxlyara1](https://t.me/maxlyara1)
- **Phone:** +7 (911) 960-08-66
