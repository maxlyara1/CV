# Maksim Lyara

**ML / AI Systems Engineer (AI Agents, Hybrid RAG, Production ML & Optimization)**

Moscow | [Telegram: @maxlyara1](https://t.me/maxlyara1) | [maks.lyara@gmail.com](mailto:maks.lyara@gmail.com) | +7 (911) 960-08-66 | [github.com/maxlyara1](https://github.com/maxlyara1)

## Summary

ML / AI Systems Engineer with 3 years of commercial experience in Pharma and FMCG. Designs and deploys production AI agent systems, hybrid RAG search, demand forecasting, and mathematical optimization systems end-to-end - from business problem formulation and data pipelines to fault-tolerant backend services and automated quality evaluation.

## Work Experience

### ML / AI Systems Engineer | JSC Akrikhin | March 2025 - Present

- **Enterprise AI Agents & Platform Core (152-FZ):** Launched **13 domain AI agents** in the unified corporate web UI (PPTX/PDF sales presentation generation and editing with visual verification, field-force copilot, operational workflows). Built shared platform modules: seamless cloud LLM provider failover, real-time PII redaction for 152-FZ compliance, prompt prefix caching, per-domain read-only DB access isolation, automated LLM-as-a-Judge quality evaluation, and analytical telemetry via Kafka CDC into ClickHouse.  
  *Stack: FastAPI, LangGraph, MCP, PostgreSQL, ClickHouse, Kafka (CDC), LLM APIs (Qwen, DeepSeek, YandexGPT)*
- **Manufacturing & Quality AI Agents (RAG, Text-to-SQL):** Launched **4 agents** across **~2,600 manufacturing SOP versions** (225k chunks), **625 internal policies** with scan detection & OCR, and quality incident records with validated SQL generation. Achieved **98.5%** QA accuracy on the quality benchmark with **0.12s** filtered hybrid search latency.  
  *Stack: Docling, Qdrant, Qwen3-Embedding, BM25, Cross-Encoder, sqlglot*
- **Retail Pharmacy Price Monitoring & Analytics:** Built daily price collection from scratch across **75 cities** (**58 pharmacy chains**) via direct API and HTML parsers with automatic fallback to a low-cost LLM on layout breaks (**97.8% completeness** at **3x lower token cost** vs. pure LLM extraction). Normalized dosage and pack catalogs, feeding data marts to **3 analytics AI agents**.  
  *Stack: Python, Playwright, ClickHouse*
- **Safety Stock Optimization:** Built a safety-stock system across **195 SKUs** via integer programming and calibrated gradient boosting (**10 monthly cycles** with SHAP + Waterfall factor attribution; featured in [Global CIO "Project of the Year 2026"](https://globalcio.ru/projectoftheyear/list/62050/)). On a 12-month backtest (2,081 decisions), cut **stockout incidents by 24%** (5.9% vs. 7.7%) at **-15% inventory value**.  
  *Stack: python-mip (CBC), CatBoost, Optuna, SHAP, ClickHouse, DataLens*
- **Data & ML Pipeline Architecture (Airflow 3):** Refactored the orchestration repository and migrated scheduled data and ML pipelines to Airflow 3 with unified project configuration, failure alerting, and structured analytical data-mart builds.  
  *Stack: Airflow 3, ClickHouse, PostgreSQL, Kafka (Debezium CDC), Docker*
- **Computer Vision for Pharmacy Shelf Audit:** Built Label Studio pre-labeling and QA workflows, fine-tuned and benchmarked package detectors (**YOLOv12** vs. **YOLOv8**), and designed two-stage shelf recognition with metric-learning SKU classification (**DINOv2**).  
  *Stack: PyTorch, YOLOv8, YOLOv12, DINOv2, Label Studio, MinIO (S3)*

### ML Engineer | Mars L.L.C. | December 2023 - December 2024

- **Sales Target Setting & B2B Outlet Retention:** Built an internal web service automating forecasting and target setting across **6 commercial KPIs** for field teams (replacing manual Excel planning). Deployed a geospatial and transactional B2B outlet churn model, **reducing active outlet churn by 7%**.  
  *Stack: Python, CatBoost, SHAP, Streamlit*
- **Shelf Compliance Vision & Catalog Structuring:** Fine-tuned a shelf-display compliance and spoofed photo-report detector for field audits (**F1 = 0.92**, **+20% display compliance**). Deployed a BERT model extracting structured attributes from raw catalog titles.  
  *Stack: PyTorch, EfficientNet-B3, Albumentations, BERT*

## Selected Projects & R&D

- **[Multimodal Video-RAG](https://github.com/maxlyara1/multimodal-video-search) (Open-Source):** Semantic video and timestamped scene search across speech transcripts, on-screen text, and visual frames. Query-modality routing and cross-modal score fusion increased **Hit@1 from 66% to 90%** (**Hit@3 = 96%**).  
  *Stack: FastAPI, Qdrant, Whisper Turbo, EasyOCR, BLIP, Qwen3-Embedding*
- **MOEX Quantitative Trading & L2 Orderbook Replay (Independent R&D):** Async gRPC L2 collector, custom C decoder for a 4.4-year archive (31 GB, 1,166 days), and an uncorrelated multi-sleeve portfolio (overnight equities, intraday FX/index futures over money-market collateral). Validated via Combinatorial Purged CV (**PBO < 0.35**) and placebo tests; **36.6% net CAGR** (**+20 pp** over risk-free), **-6.6% MaxDD**, **Sharpe > 2.2** net of fees, slippage, and taxes; live forward shadow testing.  
  *Stack: Python, C, gRPC, DuckDB, Parquet, FastAPI, Combinatorial Purged CV*
- **Local LLM Inference & Speculative Decoding (Apple Silicon / MLX):** Built 3-phase offline self-distillation (Top-64 KL) of a 60M MTP draft-head backbone with 512 frozen MoE experts, mixed 4-bit/8-bit quantization, and holdout Decision Gate overfitting control (**+21% end-to-end tok/s** at ~60k context, **D_1 acceptance: 60.5% -> 73.6%**); optimized hybrid GDN prefix-cache and SSD offload for N-gram embeddings (**-31 GB memory**).  
  *Stack: Python, MLX, PyTorch, Speculative Decoding (MTP), Quantization (4-bit/8-bit)*

## Education

- **ITMO University** | M.Sc. in Artificial Intelligence & Behavioral Economics | 2026 - 2028  
  Portfolio Competition Winner. Research: agent-based and econometric modeling of media markets under regulatory constraints.
- **RANEPA (Moscow)** | B.Sc. in Digital Economics, IEMIT | 2022 - 2026  
  GPA: 4.37/5.0. 3rd Place, RedLab Industrial Hackathon on Time-Series Anomaly Detection.

## Technical Skills

- **LLM & AI Agents:** FastAPI, LangGraph, MCP, Qdrant, BM25, Cross-Encoder, Docling, EasyOCR, Text-to-SQL, MLX, Qwen, DeepSeek, YandexGPT
- **ML & Optimization:** Python, C, PyTorch, CatBoost, LightGBM, scikit-learn, Optuna, SHAP, python-mip (CBC), Time Series, Calibration, YOLO, DINOv2
- **Infra & Languages:** Airflow 3, ClickHouse, DuckDB, PostgreSQL, Kafka (CDC), gRPC, MinIO, Docker, Git; English (B2), Russian (Native)
