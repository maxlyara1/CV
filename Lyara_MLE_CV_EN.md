# Maksim Lyara

ML / AI Systems Engineer | 3 Years Full-Time Production Experience: Multi-Agent LLMs, Hybrid RAG & Applied ML

Moscow (Open to Relocation) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Work Experience

### ML / AI Systems Engineer (Full-time) | JSC Akrikhin | Mar 2025 - Present

- *Production AI Agents:* Deployed **13 domain AI agents** (FastAPI, LangGraph, MCP) for visually verified PPTX/PDF sales-deck generation and editing, two-step action-verified workflows, and a field CRM copilot. Built the evaluation and compliance layer: automated **LLM-as-a-Judge** QA, Kafka CDC telemetry into ClickHouse, prompt prefix caching, PII redaction, and per-domain read-only DB isolation.
- *Hybrid RAG & Text-to-SQL:* Built hybrid retrieval (Qdrant, BM25, Cross-Encoder) and AST-validated Text-to-SQL (sqlglot) across ~2,600 manufacturing SOP versions (225k chunks), 625 scanned policies (Docling, OCR), and quality marts - reached **98.5% QA accuracy** and cut filtered search from 40-60s timeouts to **0.12s**.
- *Safety Stock Optimization:* Deployed a monthly inventory engine across 195 SKUs (10 cycles: python-mip/CBC, calibrated CatBoost, SHAP). Cut **stockout incidents by 24%** (5.9% vs. 7.7%) at **-15% inventory value** across 2,081 backtest decisions ([Industry Award: Global CIO Project of the Year 2026](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Retail Price Intelligence:* Built daily price ingestion from scratch across 75 cities and 58 pharmacy chains (direct APIs, Playwright, ClickHouse marts for 3 AI agents) and normalized 200+ merged dosage SKUs. Layout-break LLM fallback maintained **97.8% time-series completeness**.

### ML Engineer (Full-time) | Mars L.L.C. | Dec 2023 - Dec 2024

- *KPI Forecasting & B2B Retention:* Built a time-series forecasting and monthly target-setting web service (CatBoost, Streamlit) across 6 commercial KPIs for field sales teams. Deployed a geospatial and transactional B2B churn model (SHAP) that **cut active outlet churn by 7%**.
- *Shelf Vision & Catalog NLP:* Fine-tuned an EfficientNet-B3 detector (PyTorch, Albumentations) on field audits for display compliance and spoofed photo detection (F1 = 0.92, **+20% display compliance**). Deployed a fine-tuned BERT model for structured attribute extraction from raw catalog titles.

## Selected Projects & R&D

- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (Open-Source):* Timestamped semantic video search engine (FastAPI, Qdrant) across speech (Whisper Turbo), screen text (EasyOCR), and frame captions (BLIP). Query-modality routing and late score fusion lifted **Hit@1 from 66% to 90%** vs. ASR baseline (Hit@3 = 96%).
- *Surgical Multi-Model LLM Assembly (Qwen4-35B-A3B, MLX):* Merged **4 open-weights models** at the tensor level into one unified MoE build: kept stock Vision and lm_head byte-identical, transplanted target attention and expert layers, merged LoRA in BF16 without double quantization, and grafted an on-policy MTP draft head. A/B gating across **10+ candidates** (code, tool use, Vision) plus MLX engine patches (GPU logit mask, reasoning-only loop breaker) preserved Vision and code quality, eliminated CJK leaks, and accelerated decode by **+15-31%** (up to **145 tok/s**).

## Education

- **ITMO University** | M.Sc. in Artificial Intelligence & Behavioral Economics | 2026 - 2028  
  Merit Portfolio Winner. Research: "Agent-Based Modeling of Media Production Structure Tracking Consumer Public Opinion Dynamics under Regulatory Interventions" ([repo](https://github.com/maxlyara1/motion-picture-abm), [interactive schema](https://maxlyara1.github.io/motion-picture-abm/)).
- **RANEPA** | B.Sc. in Digital Economics | 2022 - 2026  
  3rd Place Winner, RedLab Industrial Hackathon on Time-Series Anomaly Detection ([certificate](https://drive.google.com/file/d/1aoDwQMpTtRCQLA630KmNaOZqvKnuw1dM/view?usp=sharing)).

## Technical Skills

- **LLM & AI Agents:** Large Language Models (LLM), Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL, Evaluation (LLM-as-a-Judge), Speculative Decoding, Quantization, PII, Docling, MLX, Qwen, DeepSeek
- **Machine Learning & Optimization:** Python, Machine Learning, Deep Learning, Natural Language Processing (NLP), PyTorch, CatBoost, LightGBM, scikit-learn, pandas, NumPy, Forecasting, Time Series, Optimization (python-mip/CBC), Calibration, Optuna, SHAP, Computer Vision (YOLO, DINOv2)
- **Data, MLOps & Languages:** SQL, FastAPI, REST API, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, DuckDB, Kafka (CDC), MinIO, Playwright, Docker, Linux, Git | English (B2), Russian (Native)
