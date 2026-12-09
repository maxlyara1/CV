# Maksim Lyara

**Data Scientist / Applied ML Engineer | 3 Years Full-Time Production Experience: Forecasting, Optimization & ML Systems**

Moscow (Open to Relocation) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Work Experience

### Data Scientist / ML Engineer (Full-time) | JSC Akrikhin | Mar 2025 - Present
- *Safety Stock Optimization:* Deployed a monthly inventory engine across 195 SKUs (10 cycles: python-mip/CBC, calibrated CatBoost, SHAP/Waterfall). Cut **stockout incidents by 24%** (5.9% vs. 7.7%) at **-15% inventory value** on 2,081 backtest decisions ([Global CIO Project of the Year 2026 Award](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Retail Price Intelligence:* Built daily price ingestion from scratch across 75 cities and 58 pharmacy chains (direct APIs, Playwright, ClickHouse marts for 3 AI agents), resolving 200+ merged dosage SKUs and filtering price anomalies. Selector-break LLM fallback maintained **97.8% time-series completeness**.
- *Hybrid RAG & Text-to-SQL:* Built hybrid retrieval (Qdrant, BM25, Cross-Encoder) and AST-validated Text-to-SQL (sqlglot) across ~2,600 manufacturing SOP versions (225k chunks), 625 scanned policies (Docling, OCR), and quality marts, reaching **98.5% QA accuracy** and cutting filtered search from 40-60s timeouts to **0.12s**.
- *Production AI Agents & Reliability:* Deployed **13 domain AI agents** (FastAPI, LangGraph) for visually verified PPTX/PDF deck generation, CRM analytics, and operational workflows. Built pre-first-token LLM failover, 10-15s fallback (vs. 5-min hangs), PII redaction & data-privacy compliance, **7 isolated read-only ClickHouse domains**, LLM-as-a-Judge, and Kafka CDC.

### Data Scientist / ML Engineer (Full-time) | Mars L.L.C. | Dec 2023 - Dec 2024
- *KPI Forecasting & B2B Retention:* Built an internal forecasting and target-setting service (CatBoost, Streamlit) across 6 commercial KPIs for field teams, replacing manual Excel planning. Deployed a geospatial and transactional B2B churn model (SHAP), **cutting active outlet churn by 7%**.
- *Shelf Vision & Catalog NLP:* Fine-tuned an EfficientNet-B3 detector (PyTorch, Albumentations) on field audits for display compliance and spoofed photo detection (F1 = 0.92, **+20% display compliance**). Deployed a BERT model extracting structured product attributes from raw catalog titles.

## Selected Projects & R&D
- *L2 Orderbook Replay & Validation:* Built gRPC collector, C decoder for 4.4-year L2 archive (31 GB, 1,166 days), and Point-in-Time DuckDB store. Validated strategies via Combinatorial Purged CV (**PBO < 0.35**) and placebo tests (p < 0.05), reaching **Sharpe > 2.2** (-6.6% MaxDD) net of 5-level slippage.
- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (Open-Source):* Timestamped semantic video search engine (FastAPI, Qdrant) indexing speech (Whisper Turbo), screen text (EasyOCR), and frame captions (BLIP). Query-modality routing and late score fusion lifted **Hit@1 from 66% to 90%** vs. ASR baseline (Hit@3 = 96%).

## Education
- **ITMO University** | M.Sc. in Artificial Intelligence & Behavioral Economics | 2026 - 2028
  Merit Portfolio Winner. Research: agent-based and econometric modeling of regulated media markets.
- **RANEPA** | B.Sc. in Digital Economics | 2022 - 2026
  GPA: 4.33/5.0. 3rd Place, RedLab Industrial Hackathon on Time-Series Anomaly Detection.

## Technical Skills
- **Machine Learning & Optimization:** Python, C, Machine Learning, Forecasting, Time Series, Optimization (python-mip/CBC), CatBoost, LightGBM, scikit-learn, pandas, NumPy, Calibration, Combinatorial Purged CV, Optuna, SHAP, Deep Learning, PyTorch, Computer Vision (YOLO, DINOv2)
- **NLP, LLM & Retrieval:** Natural Language Processing (NLP), Large Language Models (LLM), Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL, Evaluation (LLM-as-a-Judge), PII, BERT, Docling
- **Data, MLOps & Languages:** SQL, ClickHouse, DuckDB, PostgreSQL, Airflow 3, ETL, MLOps, FastAPI, REST API, gRPC, Kafka (CDC), MinIO, Playwright, Docker, Linux, Git | English (B2), Russian (Native)
