# Maksim Lyara

ML / AI Systems Engineer | 3 Years in Production ML: Enterprise AI Agents, Hybrid & Multimodal RAG & Applied ML

Remote (Worldwide) / Moscow | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [LinkedIn](https://www.linkedin.com/in/maksim-lyara-4b6441319/) | [github.com/maxlyara1](https://github.com/maxlyara1)

## Work Experience

### ML / AI Systems Engineer | JSC Akrikhin (Top-15 Pharma Manufacturer) | Mar 2025 - Present

- *Enterprise AI Agents:* Shipped **13 domain AI agents** (including the manufacturing and price-intelligence suites below) on FastAPI, LangGraph, and MCP. Flagship systems: a commercial PPTX/PDF/HTML deck generator and editor on live ClickHouse sales marts with deterministic layout and VLM slide self-audit, plus an in-CRM field assistant over 366 drug instructions, visit analytics, and automated reports.
- *Manufacturing & Quality AI Suite (4 Agents):* Built hybrid RAG (Qdrant, BM25, Cross-Encoder, zero-downtime Blue-Green indexing) over ~2,600 SOP versions (225k chunks) and 625 internal policies with auto scan-detection and OCR (Docling, EasyOCR), plus AST-validated Text-to-SQL (sqlglot) over 6 quality-incident marts: **98.5%** (64/65) on the QA regression suite.
- *AI Platform Observability, QA & Security:* Built streaming platform telemetry (Debezium, Kafka CDC, ClickHouse) to track usage, token spend, and failure modes, implemented streaming PII redaction (DLP), and automated E2E agent regression checks in Airflow with **LLM-as-a-Judge**.
- *Safety Stock Optimization:* Automated monthly safety-stock target optimization across 195 SKUs in Airflow (hindsight MIP labeling via python-mip/CBC, Temperature-calibrated CatBoost on 118 point-in-time features, expected-cost Policy Layer, SHAP), cutting planned stock norms by **13%** across 10 cycles and defending the methodology to the CFO for 2027 planning. On a 12-month rolling backtest (2,081 decisions): **-24% stockout incidents** (5.9% vs. 7.7%) at **-15% inventory value** ([Global CIO Project of the Year 2026](https://globalcio.ru/projectoftheyear/list/62050/)).
- *Retail Price Intelligence:* Built daily price tracking from scratch across 75 cities covering 58 pharmacy chains via direct APIs and aggregators (self-healing HTML parsing with LLM fallback on layout drift at **3x** lower token cost than pure LLM scraping, 200+ normalized dosages, **~98%** SKU time-series completeness), 20-source digests, and ClickHouse marts for AI agents.

### ML Engineer | Mars L.L.C. | Nov 2023 - Dec 2024

- *KPI Forecasting & B2B Retention:* Built a forecasting and monthly target-setting web service (CatBoost, Streamlit) from scratch across 6 commercial KPIs for field sales teams. Contributed to a geospatial and transactional B2B churn model that cut active outlet churn by **7%**.
- *Shelf Vision & Catalog NLP:* Fine-tuned an EfficientNet-B3 image classifier (PyTorch, Albumentations, F1 = 0.92) to audit shelf compliance and flag invalid or re-photographed field reports, raising compliant store displays by **20%**. Deployed a fine-tuned BERT model to extract structured attributes from raw catalog titles.

## Selected Projects & R&D

- *[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (Open-Source):* Semantic video and scene search engine (FastAPI, Qdrant, Qwen3-Embedding) across speech (Whisper Turbo), screen text (EasyOCR), and frame captions (BLIP): cross-modal late score fusion (Max-per-Modality) raised video-level **Hit@1 from 66% to 90%** vs. ASR baseline (Hit@3 = 96%).
- *Custom LLM Assembly & MLX Inference (Qwen4-35B-A3B, Apple Silicon R&D):* Built a mixed-precision 6/8-bit + BF16 multimodal MoE model from 4 open-weights checkpoints (BF16 layer transplant, fp32 LoRA, and speculative decoding MTP head) in a single quantization pass with a byte-identical Vision encoder and 100% greedy parity. Benchmarked 10+ builds and patched the MLX runtime (GPU logit mask, tool-parser fixes): sped up decode by **15-31%** (35k context, up to **145 tok/s**) and eliminated CJK token leaks and dropped tool calls.

## Education

- **ITMO University** | M.Sc. in Artificial Intelligence & Behavioral Economics | 2026 - 2028  
  Full-Tuition Merit Track Winner. Research: "Agent-Based Modeling of Media Production Structure Tracking Consumer Public Opinion Dynamics under Regulatory Interventions" ([repo](https://github.com/maxlyara1/motion-picture-abm), [interactive schema](https://maxlyara1.github.io/motion-picture-abm/)).
- **RANEPA** | B.Sc. in Digital Economics | 2022 - 2026  
  3rd Place Winner, RedLab Industrial Hackathon on Time-Series Anomaly Detection ([certificate](https://drive.google.com/file/d/1aoDwQMpTtRCQLA630KmNaOZqvKnuw1dM/view?usp=sharing)).

## Technical Skills

- **LLM & AI Agents:** LLM, VLM, RAG, AI Agents, LangGraph, Model Context Protocol (MCP), Vector Search, Qdrant, BM25, Reranking (Cross-Encoder), Text-to-SQL (sqlglot), LLM-as-a-Judge, Speculative Decoding, Quantization, PII Redaction (DLP), Docling, EasyOCR, Whisper, MLX
- **Machine Learning & Optimization:** Python, PyTorch, CatBoost, scikit-learn, pandas, NumPy, Time Series Forecasting, Mathematical Optimization (python-mip / CBC), Probability Calibration, SHAP, NLP (BERT), Computer Vision (EfficientNet)
- **Data, MLOps & Languages:** SQL, FastAPI, MLOps, ETL, Airflow 3, ClickHouse, PostgreSQL, Debezium, Kafka (CDC), Docker, Linux, Git | English (Professional Working Proficiency), Russian (Native)
