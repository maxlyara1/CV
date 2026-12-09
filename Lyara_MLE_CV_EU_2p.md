# Maksim Lyara

**ML / AI Systems Engineer | Multi-Agent LLM Architectures, Hybrid RAG, Mathematical Optimization & Inference Systems**

Moscow (Open to EU / UK Relocation) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Profile
ML / AI Systems Engineer with 3 years of full-time production experience in Pharma and global FMCG (JSC Akrikhin, Mars). Shipped 13 domain AI agents with pre-first-token LLM failover, sub-second hybrid GxP RAG (98.5% accuracy, 0.12s latency), award-winning MILP inventory optimization (-24% stockouts, -15% stock value), and custom MLX speculative-decoding kernels.

## Technical Skills
- **LLM & Agentic Systems:** Large Language Models (LLM), Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Hybrid Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL (sqlglot), Evaluation (LLM-as-a-Judge), PII, Docling, EasyOCR, Whisper, MLX, Speculative Decoding, Quantization, Qwen, DeepSeek
- **Machine Learning & Optimization:** Python, Machine Learning, Deep Learning, Natural Language Processing (NLP), PyTorch, CatBoost, LightGBM, scikit-learn, pandas, NumPy, Time Series, Forecasting, Optimization (MILP, python-mip/CBC), Calibration, Optuna, SHAP, BERT
- **Computer Vision & Multimodal:** Object Detection & Metric Learning (YOLOv8, YOLOv12, DINOv2, EfficientNet-B3), Albumentations, BLIP, Label Studio
- **Data, Backend & MLOps:** SQL, FastAPI, REST API, Streamlit, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, DuckDB, Parquet, Kafka (CDC), Vault, MinIO, Playwright, Docker, Linux, Git | English (B2), Russian (Native)

## Work Experience

### ML / AI Systems Engineer (Full-time) | JSC Akrikhin | Mar 2025 - Present
- *Production AI Agents & Reliability Layer:* Deployed **13 domain AI agents** in the corporate web UI (FastAPI, LangGraph) for visually verified PPTX/PDF deck generation, two-step ticket dispatch with action-claim verification, and a field-CRM copilot. Built pre-first-token LLM failover, **10-15s** fallback degradation (vs. 5-min hangs), prefix caching, PII redaction & data-privacy compliance, **7 isolated read-only ClickHouse domains**, LLM-as-a-Judge, and Kafka CDC.
- *Hybrid GxP RAG & Validated Text-to-SQL:* Architected hybrid retrieval (Qdrant, Qwen3-Embedding, BM25, Cross-Encoder) and AST-validated Text-to-SQL (sqlglot) across ~2,600 manufacturing SOP versions (225k chunks), 625 scanned policies (Docling, OCR), and 6 ClickHouse quality marts. Achieved **98.5% QA accuracy** and cut filtered search from 40-60s timeouts to **0.12s (>300x)**.
- *Safety Stock Mathematical Optimization:* Built and ran 10 monthly production cycles across 195 SKUs (2-6 month lead times) via integer programming (python-mip/CBC), leak-free point-in-time features, calibrated CatBoost, and SHAP/Waterfall. Cut **stockout incidents by 24%** (5.9% vs. 7.7%) at **-15% inventory value** on 2,081 backtest decisions ([Global CIO Project of the Year 2026 Award](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Retail Price Intelligence & SKU Normalization:* Built daily price ingestion from scratch across 75 cities and 58 pharmacy chains (direct REST/JSON-RPC APIs, Playwright, ClickHouse marts for 3 AI agents) and normalized 200+ merged competitor dosage SKUs. Restricted lightweight LLM extraction strictly to HTML selector breaks and maintained **97.8% time-series completeness**.
- *Data Orchestration (Airflow 3) & Shelf Vision:* Hardened Airflow 3 ML orchestration with Task-SDK silent-OOM task-failure detection and built a resilient ClickHouse standby client with automated **40-table DDL/delta recovery** during a data-center outage. Built Label Studio auto-prelabeling and QA over 4,500 shelf scenes (160.7k boxes), benchmarked YOLOv12 vs. production YOLOv8, and co-designed two-stage DINOv2 shelf recognition.

### ML Engineer (Full-time) | Mars L.L.C. | Dec 2023 - Dec 2024
- *Commercial KPI Forecasting & B2B Retention:* Built a time-series forecasting and monthly target-setting web service (CatBoost, Streamlit) across 6 commercial KPIs for field sales teams. Deployed a geospatial and transactional B2B outlet churn model with SHAP attribution that **reduced active outlet churn by 7%**.
- *Shelf Compliance Vision & Catalog NLP:* Fine-tuned an EfficientNet-B3 detector (PyTorch, Albumentations) on field store audits to verify display standards and flag spoofed photo-reports (**F1 = 0.92**, **+20% display compliance**). Deployed a fine-tuned BERT model for structured product attribute extraction from raw catalog strings.

## Selected Engineering & R&D Projects
- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (Open-Source):* Built a timestamped semantic video search engine (FastAPI, Qdrant) over multi-scale windows of speech transcripts (Whisper Turbo), deduplicated screen text (EasyOCR), and visual captions (BLIP, Qwen3-Embedding). Query-modality routing and max-per-modality late fusion lifted **Hit@1 from 66% to 90%** vs. ASR baseline (Hit@3 = 96%).
- *Local LLM Speculative Decoding (Apple Silicon / MLX):* Implemented 3-phase self-distillation (Top-64 KL) of a 60M MTP draft head with 512 frozen MoE experts, 4/8-bit quantization, and holdout validation gate (**+21% end-to-end tok/s** at ~60k context, D1 acceptance 60.5% -> 73.6%). Patched hybrid linear-attention (GDN) prefix-cache (97-99% hit rate) and SSD offload (**-31 GB RAM**).
- *Surgical Weight Assembly & MLX Runtime (Qwen4-35B-A3B, R&D):* Built a zero-double-quantization assembly pipeline (45.4 GB, 0 tensors <6-bit, <=6 GB peak RAM via CoW/Range): single-pass 6/8-bit quantization of 342 BF16 tensors, fp32 LoRA merge (160 dense modules), and on-policy MTP (K=3) head graft. Controlled A/B across 10+ builds reached **100% byte-exact greedy parity**, **+19% tok/s** at 35k tool-use context (up to 145 tok/s), GPU logit mask (98.5k IDs, 0 VRAM, 0 CJK leaks), and 0/802 silent aborts.

## Education & Honors
- **ITMO University** | M.Sc. in Artificial Intelligence & Behavioral Economics | 2026 - 2028
  Merit Portfolio Winner (Computer Science & Applied Mathematics). Research: "Agent-Based Modeling of Media Production Structure Tracking Consumer Public Opinion Dynamics under Regulatory Interventions" ([repo](https://github.com/maxlyara1/motion-picture-abm), [interactive schema](https://maxlyara1.github.io/motion-picture-abm/)).
- **RANEPA** | B.Sc. in Digital Economics | 2022 - 2026
  3rd Place Winner, RedLab Industrial Hackathon on Time-Series Anomaly Detection.
