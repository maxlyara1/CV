# Maksim Lyara · Machine Learning Engineer

I build production AI agents, retrieval systems and forecasting tools.

**[English CV · PDF](./Lyara_MLE_CV_EN.pdf)** · **[Резюме · PDF](./Lyara_MLE_CV.pdf)** · [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) · [GitHub](https://github.com/maxlyara1)

Both CVs fit on one page. For plain text, see [English](./Lyara_MLE_CV_EN.md) or [Русский](./Lyara_MLE_CV_RU.md).

## Selected work

- [Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) and its [retrieval benchmark](https://github.com/maxlyara1/multimodal-video-search/blob/main/benchmark_results.md)
- [Safety stock optimization at Akrikhin](https://globalcio.ru/projectoftheyear/list/62050/)
- [Draft KV-cache position fix](https://github.com/youssofal/MTPLX/commit/c427279f2a48cf291dc2bd1d199e4963f312218e) for Mistral 5 Nano in an open-source MTP inference project, shipped in [stable release v3.2.1](https://github.com/youssofal/MTPLX/releases/tag/v3.2.1)
- [Agent-based media market model](https://github.com/maxlyara1/motion-picture-abm) and [interactive diagram](https://maxlyara1.github.io/motion-picture-abm/)

## Build and check the PDFs

The [English](./Lyara_MLE_CV_EN.tex) and [Russian](./Lyara_MLE_CV.tex) sources share a [LuaLaTeX preamble](./cv_common.tex). Install TeX Live with IBM Plex Sans, Poppler and Python 3.10 or later. Run these commands in a Python virtual environment.

```sh
python3 -m pip install pypdf pdfminer.six 'PyMuPDF>=1.24' pdfplumber Pillow numpy
make verify
```

The check compares each PDF with its Markdown copy, including hyperlink targets and text order. It also checks page count, font embedding, dates, word spacing and selected editorial rules. These tests cover extraction by common PDF tools. Hiring platforms may interpret the same document differently.

For extra local checks, put named regular expressions in the optional, ignored file `.cv-private-rules.json` at the repository root as a JSON object. The report indicates if these rules were loaded.
