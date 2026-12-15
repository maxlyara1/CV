#!/usr/bin/env python3
"""
Check CV text extraction, structure, links, and editorial rules.

Extraction methods:
  1. pdftotext (raw)
  2. pdftotext -layout
  3. pypdf
  4. pdfminer (pdfminer.high_level.extract_text)
  5. PyMuPDF (fitz)
  6. pdfplumber (default x_tolerance=3, plus x_tolerance=1.5 parity check)

Usage:
  python3 scripts/verify_ats.py Lyara_MLE_CV.pdf --pages 1 --nda-audit
  python3 scripts/verify_ats.py Lyara_MLE_CV_EN.pdf --pages 1 --nda-audit --eu-clean
"""

import argparse
import json
import os
import re
import statistics
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path

import pymupdf as fitz
import numpy as np
import pdfplumber
import pypdf
from pdfminer.high_level import extract_text as pdfminer_extract
from PIL import Image


DATE_RE = re.compile(
    r"(?:(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|May|Jun(?:e)?|Jul(?:y)?|"
    r"Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?|"
    r"Январ[ья]|Феврал[ья]|Марта?|Апрел[ья]|Ма[йя]|Июн[ья]|Июл[ья]|Августа?|"
    r"Сентябр[ья]|Октябр[ья]|Ноябр[ья]|Декабр[ья])\s+)?20\d{2}\s*[-–—]\s*"
    r"(?:Present|настоящее\s+время|(?:(?:Jan(?:uary)?|Feb(?:ruary)?|Mar(?:ch)?|Apr(?:il)?|"
    r"May|Jun(?:e)?|Jul(?:y)?|Aug(?:ust)?|Sep(?:tember)?|Oct(?:ober)?|Nov(?:ember)?|Dec(?:ember)?|"
    r"Январ[ья]|Феврал[ья]|Марта?|Апрел[ья]|Ма[йя]|Июн[ья]|Июл[ья]|Августа?|"
    r"Сентябр[ья]|Октябр[ья]|Ноябр[ья]|Декабр[ья])\s+)?20\d{2})",
    re.IGNORECASE,
)

# Legitimate mixed-case technical / institutional terms excluded from fused-word detection
ALLOWED_CAMEL = {
    "FastAPI", "LangGraph", "ClickHouse", "PostgreSQL", "CatBoost", "PyTorch",
    "DuckDB", "EasyOCR", "LightGBM", "DataLens", "LabelStudio", "RedLab",
    "YouTube", "GitHub", "LinkedIn", "MinIO", "DeepSeek", "YandexGPT",
    "OpenAI", "MaxDD", "TensorRT", "PyMuPDF", "LaTeX", "LuaLaTeX", "XeLaTeX",
    "JavaScript", "TypeScript", "GraphQL", "MongoDB", "AutoML", "MLOps",
    "DevOps", "AirFlow", "BigTech", "NumPy", "SciPy", "OpenCV", "BioBERT",
    "RoBERTa", "DeBERTa", "HuggingFace", "LangChain", "LlamaIndex", "TextRank",
    "WordPress", "PowerPoint", "PowerBI", "Tableau", "Snowflake", "DataBricks", "Databricks",
    "FastText", "KeyBERT", "DocLing", "OpenSource", "MultiModal", "VideoRAG",
    "RAGAs", "DeepEval", "LangFuse", "LangSmith", "QdrantDB", "PgVector",
    "TimeSeries", "FineTuned", "CrossEncoder", "SelfDistillation",
    "Qwen", "OmniParse", "SmartMed", "MacBook", "AppleSilicon",
    "EfficientNet", "gRPC", "MoE", "LoRA", "QLoRA", "vLLM", "PySpark",
    "Polars", "Pydantic", "Airflow", "Playwright", "Streamlit", "Milvus",
    "Weaviate", "Pinecone", "ChromaDB", "OpenTelemetry", "Grafana",
    "FinTech", "GxP", "NoSQL", "GeoPandas", "Scikit", "XGBoost",
    "РАНХиГС", "ИТМО", "МФТИ", "ВШЭ", "МГУ", "СберТех", "ЯндексGPT",
}

# Public typography rules. Keep project-specific expressions in a local file.
NDA_PATTERNS = [
    ("em-dash (—)", re.compile(r"\u2014")),
    ("en-dash (–)", re.compile(r"\u2013")),
    ("guillemet («)", re.compile(r"\u00ab")),
    ("guillemet (»)", re.compile(r"\u00bb")),
    ("letter ё/Ё", re.compile(r"[ёЁ]")),
    ("curly quote (“/”)", re.compile(r"[\u201c\u201d]")),
]

# Additional EU/UK localization banlist (--eu-clean)
EU_CLEAN_PATTERNS = [
    ("152-FZ", re.compile(r"152[-\s]?(?:FZ|ФЗ)", re.IGNORECASE)),
    ("YandexGPT", re.compile(r"\bYandexGPT\b", re.IGNORECASE)),
    ("DataLens", re.compile(r"\bDataLens\b", re.IGNORECASE)),
    ("MOEX", re.compile(r"\bMOEX\b", re.IGNORECASE)),
    ("LQDT", re.compile(r"\bLQDT\b", re.IGNORECASE)),
    ("IEMIT", re.compile(r"\b(?:IEMIT|ИЭМИТ)\b", re.IGNORECASE)),
]


def extract_all_6(pdf_path: str) -> dict[str, str]:
    out = {}
    out["pdftotext"] = subprocess.check_output(["pdftotext", pdf_path, "-"], text=True)
    out["pdftotext_layout"] = subprocess.check_output(["pdftotext", "-layout", pdf_path, "-"], text=True)

    reader = pypdf.PdfReader(pdf_path)
    out["pypdf"] = "\n".join((p.extract_text() or "") for p in reader.pages)

    out["pdfminer"] = pdfminer_extract(pdf_path)

    doc = fitz.open(pdf_path)
    out["PyMuPDF"] = "\n".join(page.get_text("text") for page in doc)
    doc.close()

    with pdfplumber.open(pdf_path) as pdf:
        out["pdfplumber_default"] = "\n".join((p.extract_text() or "") for p in pdf.pages)
        out["pdfplumber_xt15"] = "\n".join((p.extract_text(x_tolerance=1.5) or "") for p in pdf.pages)

    return out


def count_words(text: str) -> int:
    tokens = [t for t in re.findall(r"\S+", text) if t not in {"•", "|", "-", "–", "—"}]
    return len(tokens)


def check_word_collapses(texts: dict[str, str]) -> dict:
    counts = {k: count_words(v) for k, v in texts.items()}
    core_keys = ["pdftotext", "pdftotext_layout", "pypdf", "pdfminer", "PyMuPDF", "pdfplumber_default"]
    core_vals = [counts[k] for k in core_keys]
    max_w, min_w = max(core_vals), min(core_vals)
    spread_pct = ((max_w - min_w) / max_w * 100.0) if max_w else 0.0
    plumber_delta = abs(counts["pdfplumber_default"] - counts["pdfplumber_xt15"])

    suspicious = {}
    for k in core_keys:
        bad = []
        for tok in re.findall(r"\S+", texts[k]):
            clean = tok.strip(".,;:()[]\"'«»")
            if not clean or clean.startswith(("http", "www.", "github.com", "linkedin.com", "t.me", "mailto:")):
                continue
            if "@" in clean or "/" in clean:
                continue
            if re.search(r"[а-яё][А-ЯЁ]", clean) and clean not in ALLOWED_CAMEL:
                bad.append(clean)
                continue
            if re.search(r"[а-яёА-ЯЁ][A-Za-z]|[A-Za-z][а-яёА-ЯЁ]", clean) and "-" not in clean:
                bad.append(clean)
                continue
            if len(clean) >= 28 and "-" not in clean:
                bad.append(clean)
                continue
            if re.search(r"[a-z][A-Z]", clean):
                parts = re.split(r"[-+&]", clean)
                if any(re.search(r"[a-z][A-Z]", p) and p not in ALLOWED_CAMEL for p in parts):
                    bad.append(clean)
        if bad:
            suspicious[k] = bad[:15]

    return {
        "word_counts": counts,
        "core_min": min_w,
        "core_max": max_w,
        "spread_pct": round(spread_pct, 2),
        "pdfplumber_xt3_vs_xt15_delta": plumber_delta,
        "suspicious_fused_tokens": suspicious,
        "pass": (spread_pct <= 1.0 and plumber_delta == 0 and not suspicious),
    }


def check_char_hygiene(texts: dict[str, str]) -> dict:
    core_keys = ["pdftotext", "pdftotext_layout", "pypdf", "pdfminer", "PyMuPDF", "pdfplumber_default"]
    u037e = {k: texts[k].count("\u037e") for k in core_keys}
    ufffd = {k: texts[k].count("\ufffd") for k in core_keys}
    semicolons = {k: texts[k].count(";") for k in core_keys}
    ctrl = {
        k: len([c for c in texts[k] if ord(c) < 32 and c not in "\n\r\t\x0c"])
        for k in core_keys
    }
    semi_vals = set(semicolons.values())
    passed = (
        all(v == 0 for v in u037e.values())
        and all(v == 0 for v in ufffd.values())
        and all(v == 0 for v in ctrl.values())
        and len(semi_vals) == 1
    )
    return {
        "u037e_counts": u037e,
        "ufffd_counts": ufffd,
        "control_char_counts": ctrl,
        "ascii_semicolon_counts": semicolons,
        "pass": passed,
    }


def check_hyphenation(texts: dict[str, str]) -> dict:
    core_keys = ["pdftotext", "pdftotext_layout", "pypdf", "pdfminer", "PyMuPDF", "pdfplumber_default"]
    breaks = {}
    for k in core_keys:
        found = re.findall(r"[A-Za-zА-Яа-яёЁ0-9]+-[ \t]*\n[ \t]*[A-Za-zА-Яа-яёЁ0-9]+", texts[k])
        breaks[k] = [f.replace("\n", "\\n") for f in found]
    orphan_sub = {}
    for k in core_keys:
        found = re.findall(r"(?:^|\n)[ \t]*[0-9][ \t]*(?:\n|$)", texts[k])
        if found:
            orphan_sub[k] = [f.strip() for f in found]
    passed = all(len(v) == 0 for v in breaks.values()) and not orphan_sub
    return {
        "hyphen_breaks": breaks,
        "orphan_single_digit_lines": orphan_sub,
        "pass": passed,
    }


def check_dates(texts: dict[str, str]) -> dict:
    same_line_parsers = ["pdftotext_layout", "pypdf", "pdfminer", "PyMuPDF", "pdfplumber_default"]
    issues = {}
    found_dates = {}

    for k in same_line_parsers:
        lines = [ln.strip() for ln in texts[k].splitlines() if ln.strip()]
        dates_here = []
        bad = []
        for idx, ln in enumerate(lines):
            for m in DATE_RE.finditer(ln):
                d = m.group(0)
                dates_here.append(d)
                remainder = (ln[: m.start()] + ln[m.end() :]).strip(" |•-–—\t")
                if len(remainder) < 5:
                    bad.append(f"standalone date line {idx}: '{ln}'")
        found_dates[k] = dates_here
        if bad:
            issues[k] = bad

    raw_lines = [ln.strip() for ln in texts["pdftotext"].splitlines() if ln.strip()]
    raw_dates = []
    raw_bad = []
    prev_was_date = False
    for idx, ln in enumerate(raw_lines):
        m = DATE_RE.search(ln)
        if m:
            d = m.group(0)
            raw_dates.append(d)
            remainder = (ln[: m.start()] + ln[m.end() :]).strip(" |•-–—\t")
            if len(remainder) < 5:
                if prev_was_date:
                    raw_bad.append(f"clustered orphan date at line {idx}: '{ln}'")
                elif idx == 0:
                    raw_bad.append(f"leading orphan date at line 0: '{ln}'")
                else:
                    prev_ln = raw_lines[idx - 1]
                    if prev_ln == "•" or prev_ln.startswith("•"):
                        raw_bad.append(f"date detached below bullet '{prev_ln[:40]}': '{ln}'")
                    elif prev_ln.endswith(".") and "|" not in prev_ln:
                        raw_bad.append(f"date detached below description sentence '{prev_ln[:50]}': '{ln}'")
            prev_was_date = True
        else:
            prev_was_date = False
    found_dates["pdftotext"] = raw_dates
    if raw_bad:
        issues["pdftotext"] = raw_bad

    date_counts = {k: len(v) for k, v in found_dates.items()}
    count_parity = len(set(date_counts.values())) == 1 and next(iter(date_counts.values())) > 0

    return {
        "date_counts": date_counts,
        "sample_dates": found_dates.get("pdfminer", []),
        "issues": issues,
        "pass": (not issues and count_parity),
    }


def check_nda_and_eu(texts: dict[str, str], nda_audit: bool, eu_clean: bool) -> dict:
    # Inspect PyMuPDF + pdftotext + pdfminer union so no broken line escapes detection
    corpus = "\n".join([texts["PyMuPDF"], texts["pdftotext"], texts["pdfminer"]])
    hits = {}
    local_path = Path(__file__).resolve().parents[1] / ".cv-private-rules.json"
    if nda_audit:
        if local_path.is_file():
            local = json.loads(local_path.read_text(encoding="utf-8"))
            for idx, pattern in enumerate(local.values(), 1):
                if re.search(pattern, corpus):
                    hits[f"local rule {idx}"] = ["match"]
        for label, rx in NDA_PATTERNS:
            m = rx.findall(corpus)
            if m:
                hits[f"NDA:{label}"] = list(dict.fromkeys(m))[:5]
    if eu_clean:
        for label, rx in EU_CLEAN_PATTERNS:
            m = rx.findall(corpus)
            if m:
                hits[f"EU:{label}"] = list(dict.fromkeys(m))[:5]
    return {
        "nda_audit_enabled": nda_audit,
        "local_rules_loaded": nda_audit and local_path.is_file(),
        "eu_clean_enabled": eu_clean,
        "violations": hits,
        "pass": (not hits),
    }


def check_fonts(pdf_path: str) -> dict:
    raw = subprocess.check_output(["pdffonts", pdf_path], text=True)
    lines = [ln for ln in raw.splitlines() if ln.strip()]
    fonts = []
    legacy = []
    bad_uni = []
    for ln in lines[2:]:
        parts = ln.split()
        if len(parts) < 8:
            continue
        emb, sub, uni = parts[-5], parts[-4], parts[-3]
        name = parts[0]
        ftype = " ".join(parts[1:-6])
        fonts.append({"name": name, "type": ftype, "emb": emb, "sub": sub, "uni": uni})
        if "CMSY" in name.upper() or "Type 1" in ftype or "Type 3" in ftype:
            legacy.append(f"{name} ({ftype})")
        if emb != "yes" or uni != "yes":
            bad_uni.append(f"{name} (emb={emb}, uni={uni})")

    return {
        "fonts": fonts,
        "legacy_fonts": legacy,
        "non_embedded_or_no_tounicode": bad_uni,
        "pass": (len(fonts) > 0 and not legacy and not bad_uni),
    }


def check_links(pdf_path: str) -> dict:
    doc = fitz.open(pdf_path)
    links = []
    bad = []
    for pno, page in enumerate(doc):
        for lk in page.get_links():
            uri = lk.get("uri")
            rect = lk.get("from")
            if uri is None:
                continue
            w = rect.width if rect else 0
            h = rect.height if rect else 0
            links.append({
                "page": pno + 1,
                "uri": uri,
                "rect_pt": [round(rect.x0, 1), round(rect.y0, 1), round(rect.x1, 1), round(rect.y1, 1)],
            })
            if w <= 1 or h <= 1 or not uri.startswith(("http://", "https://", "mailto:", "tel:")):
                bad.append({"uri": uri, "w": w, "h": h})
    doc.close()
    return {
        "count": len(links),
        "links": links,
        "invalid": bad,
        "pass": (len(links) > 0 and not bad),
    }


def _analyze_png(png_path: str, dpi: float = 150.0) -> dict:
    im = Image.open(png_path).convert("L")
    arr = np.array(im, dtype=np.float32)
    h, w = arr.shape
    px_to_cm = 2.54 / dpi
    ink_250 = arr < 250
    ink_240 = arr < 240
    eff_ink = (255.0 - arr) / 255.0

    ys, xs = np.where(ink_250)
    if len(xs) > 0:
        x0, x1 = int(xs.min()), int(xs.max())
        y0, y1 = int(ys.min()), int(ys.max())
        margins_cm = {
            "left": round(x0 * px_to_cm, 2),
            "right": round((w - 1 - x1) * px_to_cm, 2),
            "top": round(y0 * px_to_cm, 2),
            "bottom": round((h - 1 - y1) * px_to_cm, 2),
        }
        bbox = arr[y0 : y1 + 1, x0 : x1 + 1]
        bbox_area_pct = round(bbox.size / arr.size * 100.0, 2)
        bbox_ink_250_pct = round(float((bbox < 250).mean()) * 100.0, 2)
        bbox_blank_rows_pct = round(float((bbox >= 250).all(axis=1).mean()) * 100.0, 2)
    else:
        margins_cm = {}
        bbox_area_pct = 0.0
        bbox_ink_250_pct = 0.0
        bbox_blank_rows_pct = 100.0

    return {
        "png_px": [w, h],
        "margins_cm": margins_cm,
        "bbox_area_pct": bbox_area_pct,
        "page_ink_lt250_pct": round(float(ink_250.mean()) * 100.0, 2),
        "page_ink_lt240_pct": round(float(ink_240.mean()) * 100.0, 2),
        "page_eff_ink_pct": round(float(eff_ink.mean()) * 100.0, 2),
        "page_whitespace_pct": round(100.0 - float(ink_250.mean()) * 100.0, 2),
        "bbox_ink_lt250_pct": bbox_ink_250_pct,
        "bbox_whitespace_pct": round(100.0 - bbox_ink_250_pct, 2),
        "bbox_blank_rows_pct": bbox_blank_rows_pct,
    }


def check_geometry_and_spaces(pdf_path: str, expect_pages: int) -> dict:
    doc = fitz.open(pdf_path)
    page_count = len(doc)
    page_w_pt = doc[0].rect.width
    page_h_pt = doc[0].rect.height
    size_char_counts = Counter()
    for page in doc:
        d = page.get_text("dict")
        for b in d["blocks"]:
            if b.get("type") != 0:
                continue
            for ln in b["lines"]:
                for sp in ln["spans"]:
                    txt = sp["text"].strip()
                    if txt:
                        size_char_counts[round(sp["size"], 2)] += len(txt)
    doc.close()

    literal_spaces = 0
    interword_gaps = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            chars = page.chars
            literal_spaces += sum(1 for c in chars if c.get("text") == " ")
            non_sp = [c for c in chars if c.get("text", "").strip() != ""]
            lines_map = {}
            for c in non_sp:
                y_key = round(c["top"] / 2.0) * 2.0
                lines_map.setdefault(y_key, []).append(c)
            for lchars in lines_map.values():
                lchars.sort(key=lambda c: c["x0"])
                for a, b in zip(lchars, lchars[1:]):
                    gap = b["x0"] - a["x1"]
                    if 1.2 <= gap <= 12.0:
                        interword_gaps.append(gap)

    gap_stats = {}
    if interword_gaps:
        interword_gaps.sort()
        below_3 = sum(1 for g in interword_gaps if g < 3.0)
        gap_stats = {
            "count": len(interword_gaps),
            "min_pt": round(min(interword_gaps), 2),
            "p10_pt": round(interword_gaps[int(0.10 * len(interword_gaps))], 2),
            "median_pt": round(statistics.median(interword_gaps), 2),
            "below_3pt_count": below_3,
            "below_3pt_pct": round(below_3 / len(interword_gaps) * 100.0, 1),
        }

    pages_visual = []
    with tempfile.TemporaryDirectory() as tmpd:
        prefix = os.path.join(tmpd, "page")
        subprocess.check_call(["pdftoppm", "-png", "-r", "150", pdf_path, prefix])
        pngs = sorted(f for f in os.listdir(tmpd) if f.endswith(".png"))
        for idx, fn in enumerate(pngs, 1):
            v = _analyze_png(os.path.join(tmpd, fn))
            v["page"] = idx
            pages_visual.append(v)

    top_sizes = sorted(size_char_counts.items(), key=lambda x: -x[1])
    body_size_pt = top_sizes[0][0] if top_sizes else 0.0

    return {
        "page_count": page_count,
        "expected_pages": expect_pages,
        "page_size_pt": [round(page_w_pt, 2), round(page_h_pt, 2)],
        "body_font_size_pt": body_size_pt,
        "font_size_distribution_chars": dict(sorted(size_char_counts.items())),
        "literal_u0020_spaces": literal_spaces,
        "interword_gaps": gap_stats,
        "visual": pages_visual[0] if pages_visual else {},
        "pages_visual": pages_visual,
        "pass": (page_count == expect_pages and literal_spaces > 100),
    }


def check_markdown(path: str, texts: dict[str, str], links: list[dict]) -> dict:
    """Compare CV copy, reading order and PDF destinations with the plain-text edition."""
    source = Path(path).read_text(encoding="utf-8")
    inline = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    expected = Counter(url for _, url in inline.findall(source))
    actual = Counter(link["uri"] for link in links)
    plain = inline.sub(r"\1", source).replace("**", "")
    plain = re.sub(r"^(?:#{1,3}|-)\s+", "", plain, flags=re.MULTILINE)

    def tokens(text: str) -> list[str]:
        return [s.casefold() for s in text.split() if s not in {"•", "|"}]

    reference = tokens(plain)
    mismatch = {}
    for parser, text in texts.items():
        parsed = tokens(text)
        if parsed != reference:
            i = next((i for i, (a, b) in enumerate(zip(reference, parsed)) if a != b),
                     min(len(reference), len(parsed)))
            mismatch[parser] = {"word": i + 1, "expected": reference[i:i+3], "found": parsed[i:i+3]}
    return {
        "pass": bool(expected) and expected == actual and not mismatch,
        "missing_links": list((expected - actual).elements()),
        "extra_links": list((actual - expected).elements()),
        "text_differences": mismatch,
    }


def verify_pdf(pdf_path: str, expect_pages: int = 1, nda_audit: bool = False, eu_clean: bool = False,
               markdown: str | None = None) -> dict:
    texts = extract_all_6(pdf_path)
    report = {
        "pdf": os.path.abspath(pdf_path),
        "word_parity": check_word_collapses(texts),
        "char_hygiene": check_char_hygiene(texts),
        "hyphenation": check_hyphenation(texts),
        "dates": check_dates(texts),
        "fonts": check_fonts(pdf_path),
        "links": check_links(pdf_path),
        "geometry": check_geometry_and_spaces(pdf_path, expect_pages=expect_pages),
    }

    checks = [
        ("word_parity", report["word_parity"]["pass"]),
        ("char_hygiene", report["char_hygiene"]["pass"]),
        ("hyphenation", report["hyphenation"]["pass"]),
        ("dates", report["dates"]["pass"]),
        ("fonts", report["fonts"]["pass"]),
        ("links", report["links"]["pass"]),
        ("geometry", report["geometry"]["pass"]),
    ]

    if markdown:
        report["markdown"] = check_markdown(markdown, texts, report["links"]["links"])
        checks.append(("markdown", report["markdown"]["pass"]))
    if nda_audit or eu_clean:
        report["nda_eu"] = check_nda_and_eu(texts, nda_audit=nda_audit, eu_clean=eu_clean)
        checks.append(("nda_eu", report["nda_eu"]["pass"]))

    report["all_pass"] = all(ok for _, ok in checks)
    report["summary"] = {k: ("PASS" if ok else "FAIL") for k, ok in checks}
    return report


def print_human_report(rep: dict) -> None:
    print(f"=== ATS Verification: {os.path.basename(rep['pdf'])} ===")
    print(f"OVERALL: {'PASS' if rep['all_pass'] else 'FAIL'}  {rep['summary']}")
    wp = rep["word_parity"]
    print(
        f"  Word counts: {wp['word_counts']} "
        f"(spread={wp['spread_pct']}%, plumber_xt3_vs_1.5={wp['pdfplumber_xt3_vs_xt15_delta']})"
    )
    if wp["suspicious_fused_tokens"]:
        print(f"  [!] Suspicious fused tokens: {wp['suspicious_fused_tokens']}")
    ch = rep["char_hygiene"]
    print(
        f"  Chars: U+037E={set(ch['u037e_counts'].values())} "
        f"U+FFFD={set(ch['ufffd_counts'].values())} ASCII';'={set(ch['ascii_semicolon_counts'].values())}"
    )
    hy = rep["hyphenation"]
    print(
        f"  Hyphen breaks: {sum(len(v) for v in hy['hyphen_breaks'].values())} "
        f"| Orphan digit lines: {hy['orphan_single_digit_lines']}"
    )
    if any(hy["hyphen_breaks"].values()):
        print(f"  [!] Hyphen details: {hy['hyphen_breaks']}")
    dt = rep["dates"]
    print(f"  Dates: counts={dt['date_counts']} issues={dt['issues']}")
    if "markdown" in rep and not rep["markdown"]["pass"]:
        print(f"  Markdown mismatch: {rep['markdown']}")
    if "nda_eu" in rep:
        ne = rep["nda_eu"]
        print(
            f"  Editorial checks (local rules={ne['local_rules_loaded']}, locale={ne['eu_clean_enabled']}): "
            f"violations={ne['violations']}"
        )
    fn = rep["fonts"]
    print(f"  Fonts ({len(fn['fonts'])}): {[f['name'] for f in fn['fonts']]} | Legacy={fn['legacy_fonts']}")
    lk = rep["links"]
    print(f"  Links: {lk['count']} intact, {len(lk['invalid'])} invalid")
    gm = rep["geometry"]
    print(
        f"  Layout: {gm['page_count']}/{gm['expected_pages']}p | body={gm['body_font_size_pt']}pt "
        f"| literal_spaces={gm['literal_u0020_spaces']} | gaps={gm['interword_gaps']}"
    )
    for v in gm["pages_visual"]:
        print(
            f"  Visual p{v['page']}: margins_cm={v['margins_cm']} | bbox_area={v['bbox_area_pct']}% "
            f"| page_ink(<250)={v['page_ink_lt250_pct']}% | page_white={v['page_whitespace_pct']}% "
            f"| bbox_white={v['bbox_whitespace_pct']}% | blank_rows={v['bbox_blank_rows_pct']}%"
        )


def main() -> int:
    ap = argparse.ArgumentParser(description="Check the structure and content of compiled PDF CVs.")
    ap.add_argument("pdfs", nargs="+", help="Path(s) to compiled PDF file(s)")
    ap.add_argument("--pages", type=int, default=1, help="Expected page count (default: 1)")
    ap.add_argument("--nda-audit", action="store_true", help="Fail on NDA-forbidden terms and forbidden punctuation")
    ap.add_argument("--eu-clean", action="store_true", help="Fail on RF-localized terms (152-FZ, YandexGPT, DataLens, MOEX, LQDT, IEMIT)")
    ap.add_argument("--markdown", help="Compare one PDF to its Markdown version")
    ap.add_argument("--json", action="store_true", help="Print full JSON report")
    args = ap.parse_args()

    if args.markdown and len(args.pdfs) != 1:
        ap.error("--markdown requires exactly one PDF")
    all_ok = True
    reports = []
    for p in args.pdfs:
        rep = verify_pdf(p, expect_pages=args.pages, nda_audit=args.nda_audit, eu_clean=args.eu_clean, markdown=args.markdown)
        reports.append(rep)
        if not rep["all_pass"]:
            all_ok = False
        if not args.json:
            print_human_report(rep)
            print()

    if args.json:
        print(json.dumps(reports if len(reports) > 1 else reports[0], ensure_ascii=False, indent=2))

    return 0 if all_ok else 1


if __name__ == "__main__":
    sys.exit(main())
