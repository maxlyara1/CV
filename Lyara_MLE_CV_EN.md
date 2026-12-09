# Maksim Lyara

ML / AI Systems Engineer | 3 Years Full-Time Production Experience: Enterprise AI Agents, Multimodal RAG & Applied ML

Moscow (Open to Relocation) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Work Experience

### ML / AI Systems Engineer (Full-time) | JSC Akrikhin | Mar 2025 - Present

- *Multimodal Decks & CRM Assistant:* Shipped **13 domain AI agents** (FastAPI, LangGraph, MCP): an agent that builds and directly edits PPTX/PDF/HTML decks on live ClickHouse sales data with VLM slide self-audit (used unedited at company-wide webinars and training) and an in-CRM assistant for field teams over 366 drug instructions (**0.92 recall@8**) and visit analytics.
- *Manufacturing & Quality AI Suite (4 Agents):* Built hybrid search (Qdrant, BM25, Cross-Encoder) and AST Text-to-SQL (sqlglot) across ~2,600 SOP versions (225k chunks), 625 scanned policies (Docling, EasyOCR), and quality marts: **98.5% accuracy**, search latency cut from 40-60s to **0.12s**.
- *AI Platform Impact & Benchmarks:* Built real-time employee time-savings and adoption telemetry (Kafka CDC, ClickHouse, weekly LLM executive insights, **LLM-as-a-Judge** QA) and benchmarked **5 enterprise LLMs** on the SOP corpus and **9 ASR models**.
- *Safety Stock Optimization:* Automated monthly norm calculation across 195 SKUs in Airflow (10 cycles: python-mip/CBC, calibrated CatBoost, SHAP explainability), defended to the CFO for regular 2027 supply planning: **-24% stockout incidents** (5.9% vs. 7.7%) at **-15% inventory value** across 2,081 decisions ([Global CIO Project of the Year 2026](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Retail Price Intelligence:* Built daily price tracking from scratch across 75 cities and 58 pharmacy chains (direct APIs, Playwright, 200+ normalized dosages, **97.8% completeness**), automated 20-source daily digests, and ClickHouse marts for 3 AI agents.

### ML Engineer (Full-time) | Mars L.L.C. | Dec 2023 - Dec 2024

- *KPI Forecasting & B2B Retention:* Built a time-series forecasting and monthly target-setting web service (CatBoost, Streamlit) across 6 commercial KPIs for field sales teams. Deployed a geospatial and transactional B2B churn model (SHAP) that **cut active outlet churn by 7%**.
- *Shelf Vision & Catalog NLP:* Fine-tuned an EfficientNet-B3 detector (PyTorch, Albumentations) on field audits for display compliance and spoofed photo detection (F1 = 0.92, **+20% display compliance**). Deployed a fine-tuned BERT model for structured attribute extraction from raw catalog titles.

## Selected Projects & R&D

- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (Open-Source):* Timestamped semantic video search engine (FastAPI, Qdrant) across speech (Whisper Turbo), screen text (EasyOCR), and frame captions (BLIP). Query-modality routing and late score fusion lifted **Hit@1 from 66% to 90%** vs. ASR baseline (Hit@3 = 96%).
- *Surgical LLM Assembly (Qwen4-35B-A3B, MLX):* Merged **4 open-weights models** without double quantization: kept stock Vision and lm_head intact, transplanted target attention and expert layers, merged LoRA in BF16, and grafted an on-policy MTP draft head. A/B gating across 10+ builds and MLX patches (GPU logit mask, reasoning-only loop breaker) eliminated CJK leaks and accelerated decode by **+15-31%** (up to **145 tok/s**).

## Education

- **ITMO University** | M.Sc. in Artificial Intelligence & Behavioral Economics | 2026 - 2028  
  Merit Portfolio Winner. Research: "Agent-Based Modeling of Media Production Structure Tracking Consumer Public Opinion Dynamics under Regulatory Interventions" ([repo](https://github.com/maxlyara1/motion-picture-abm), [interactive schema](https://maxlyara1.github.io/motion-picture-abm/)).
- **RANEPA** | B.Sc. in Digital Economics | 2022 - 2026  
  3rd Place Winner, RedLab Industrial Hackathon on Time-Series Anomaly Detection ([certificate](https://drive.google.com/file/d/1aoDwQMpTtRCQLA630KmNaOZqvKnuw1dM/view?usp=sharing)).

## Technical Skills

- **LLM & AI Agents:** Large Language Models (LLM), VLM, Retrieval-Augmented Generation (RAG), AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL, Evaluation (LLM-as-a-Judge), Speculative Decoding, Quantization, PII, Docling, MLX, Qwen, DeepSeek
- **Machine Learning & Optimization:** Python, Machine Learning, Deep Learning, Natural Language Processing (NLP), PyTorch, CatBoost, LightGBM, scikit-learn, pandas, NumPy, Forecasting, Time Series, Optimization (python-mip/CBC), Calibration, Optuna, SHAP, Computer Vision (YOLO, DINOv2)
- **Data, MLOps & Languages:** SQL, FastAPI, REST API, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, DuckDB, Kafka (CDC), MinIO, Playwright, Docker, Linux, Git | English (B2), Russian (Native)
