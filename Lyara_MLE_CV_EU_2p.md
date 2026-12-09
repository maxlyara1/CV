# Maksim Lyara

**ML / AI Systems Engineer | Multi-Agent LLM Architectures, Hybrid RAG, Mathematical Optimization & Inference Systems**

Moscow (Open to EU / UK Relocation) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Profile
ML / AI Systems Engineer with 3 years of full-time production experience in Pharma and global FMCG (JSC Akrikhin, Mars), taking systems from mathematical formulation and data pipelines to fault-tolerant backend deployment. Proven delivery across multi-agent LLM platforms, sub-second hybrid RAG, integer-programming inventory optimization, and LLM inference optimization.

## Technical Skills
- **LLM & Agentic Systems:** Large Language Models (LLM), Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Hybrid Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL (sqlglot), Evaluation (LLM-as-a-Judge), PII, Docling, EasyOCR, Whisper, MLX, Speculative Decoding, Quantization, Qwen, DeepSeek
- **Machine Learning & Optimization:** Python, C, Machine Learning, Deep Learning, Natural Language Processing (NLP), PyTorch, CatBoost, LightGBM, scikit-learn, pandas, NumPy, Time Series, Forecasting, Optimization (MILP, python-mip/CBC), Calibration, Combinatorial Purged CV, Optuna, SHAP, BERT
- **Computer Vision & Multimodal:** Object Detection & Metric Learning (YOLOv8, YOLOv12, DINOv2, EfficientNet-B3), Albumentations, BLIP, Label Studio
- **Data, Backend & MLOps:** SQL, FastAPI, REST API, gRPC, Streamlit, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, DuckDB, Parquet, Kafka (CDC), Vault, MinIO, Playwright, Docker, Linux, Git | English (B2), Russian (Native)

## Work Experience

### ML / AI Systems Engineer (Full-time) | JSC Akrikhin | Mar 2025 - Present
- *Production AI Agents & Reliability Layer:* Deployed **13 domain AI agents** in the corporate web UI (FastAPI, LangGraph), including visually verified PPTX/PDF deck generation, two-step ticket dispatch with action-claim checks, and a CRM copilot. Built pre-first-token LLM failover, **10-15s** fallback degradation (eliminating 5-min hangs), prefix caching, PII redaction & data-privacy compliance, **7 isolated read-only ClickHouse domains**, LLM-as-a-Judge, and Kafka CDC.
- *Hybrid GxP RAG & Validated Text-to-SQL:* Architected hybrid retrieval (Qdrant, Qwen3-Embedding, BM25, Cross-Encoder) and AST-validated Text-to-SQL (sqlglot) across ~2,600 manufacturing SOP versions (225k chunks), 625 scanned policies (Docling, OCR), and 6 ClickHouse quality marts. Achieved **98.5% QA accuracy** and cut filtered search from 40-60s timeouts to **0.12s (>300x)**.
- *Safety Stock Mathematical Optimization:* Built and ran 10 monthly production cycles across 195 SKUs (2-6 month lead times) combining integer programming (python-mip/CBC), point-in-time features, calibrated CatBoost, and SHAP/Waterfall. Cut **stockout incidents by 24%** (5.9% vs. 7.7%) at **-15% inventory value** on 2,081 backtest decisions ([Global CIO Project of the Year 2026 Award](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Retail Price Intelligence & SKU Normalization:* Built daily price ingestion from scratch across 75 cities and 58 pharmacy chains via direct APIs and Playwright, powering ClickHouse marts and 3 AI agents. Resolved 200+ merged dosage SKUs, filtered >3x price anomalies, and triggered lightweight LLM fallback strictly on selector breaks, maintaining **97.8% time-series completeness**.
- *Data Orchestration (Airflow 3) & Shelf Vision:* Refactored Airflow 3 orchestration with modular configs, Vault secrets, and silent-OOM task-failure detection, and built a resilient ClickHouse standby client and **40-table DDL/backfill recovery** during a data-center outage. Built Label Studio auto-prelabeling and QA over 4,500 shelf scenes (160.7k boxes), benchmarked YOLOv12 vs. production YOLOv8, and co-designed two-stage DINOv2 shelf recognition.

### ML Engineer (Full-time) | Mars L.L.C. | Dec 2023 - Dec 2024
- *Commercial KPI Forecasting & B2B Retention:* Built an internal time-series forecasting and target-setting web service (CatBoost, Streamlit) automating monthly planning across 6 commercial KPIs for field teams in place of manual Excel rollups. Deployed a geospatial and transactional B2B churn model (SHAP), **reducing active outlet churn by 7%**.
- *Shelf Compliance Vision & Catalog NLP:* Fine-tuned an EfficientNet-B3 detector (PyTorch, Albumentations) on field store audits to verify display standards and flag spoofed photo-reports (**F1 = 0.92**, **+20% display compliance**). Deployed a BERT model extracting structured product attributes from raw catalog strings.

## Selected Engineering & R&D Projects
- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (Open-Source):* Built a timestamped semantic video search engine (FastAPI, Qdrant) indexing multi-scale windows across speech transcripts (Whisper Turbo), deduplicated screen text (EasyOCR), and visual captions (BLIP, Qwen3-Embedding). Query-modality routing and max-per-modality late fusion lifted **Hit@1 from 66% to 90%** vs. ASR baseline (Hit@3 = 96%).
- *Local LLM Speculative Decoding (Apple Silicon / MLX):* Implemented 3-phase self-distillation (Top-64 KL) of a 60M MTP draft head with 512 frozen MoE experts, 4/8-bit quantization, and holdout validation gate (**+21% end-to-end tok/s** at ~60k context, D1 acceptance 60.5% -> 73.6%). Patched hybrid linear-attention (GDN) prefix-cache (97-99% hit rate) and SSD offload (**-31 GB RAM**).
- *L2 Limit-Order-Book Replay & Time-Series Validation (R&D):* Engineered a gRPC collector, C binary decoder for a 4.4-year L2 archive (31 GB, 1,166 trading days), and leak-free Point-in-Time DuckDB/Parquet store. Validated multi-horizon strategies via Combinatorial Purged CV (**PBO < 0.35**) and placebo tests (p < 0.05), reaching **Sharpe > 2.2** (-6.6% MaxDD) net of 5-level book slippage.

## Education & Honors
- **ITMO University** | M.Sc. in Artificial Intelligence & Behavioral Economics | 2026 - 2028
  Merit Portfolio Competition Winner (Computer Science & Applied Mathematics). Graduate research: agent-based and econometric modeling of regulated media markets and opinion dynamics.
- **RANEPA** | B.Sc. in Digital Economics | 2022 - 2026
  GPA: 4.33/5.0. 3rd Place Winner, RedLab Industrial Hackathon on Time-Series Anomaly Detection.
